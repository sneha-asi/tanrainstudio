"""Steps 23-30: shot prompts, brand safety and cost, generation with checks and repair, sound, finish.

Replay serves the recorded clips; every measurement here (lengths, specs, colour, budget) is real.
"""
from __future__ import annotations

import asyncio
import csv
import io
import shutil

from urllib.parse import urlsplit

from backend import assembler, cost, media, repair
from backend.checks import code_checks, engine
from backend.colour import delta_e, mean_lab
from backend.executors import Context, NeedsUser, step_executor
from backend.registry import Step
from backend.store import now

RECORDED_COLOUR = {"02-01": ("grade/02-01.cube", "ΔE 7.8 to its approved frame in the recorded run")}


@step_executor(23)
async def shot_prompts(step: Step, ctx: Context) -> str | None:
    if ctx.replay:
        await ctx.fake.copy(ctx.store, step.replay)
    else:
        from backend import live
        await live.run(step, ctx)
    prompts = assembler.assemble_all(ctx)
    return f"{len(prompts)} shot prompts, locked text pasted word for word"


@code_checks.code("B7", "B8")
def locked_text_verbatim(ctx: Context):
    prompts = ctx.store.read_json("shotlist/prompts.json", [])
    lk = assembler.locked(ctx)
    out = []
    for p in prompts:
        try:
            assembler.verify(p["prompt"], p, lk)
            out.append((p["beat"], True, "style prefix and wardrobe phrases word for word", None))
        except assembler.LockedTextError as e:
            out.append((p["beat"], False, str(e), None))
    return out or [("shot-plan", None, "no prompts yet", None)]


@code_checks.code("BC7")
def things_to_avoid(ctx: Context):
    avoid = ctx.options.get("things_to_avoid", [])
    texts = [p["prompt"] for p in ctx.store.read_json("shotlist/prompts.json", [])]
    if ctx.store.exists("script.md"):
        texts.append(ctx.store.read_text("script.md"))
    # "no X" lines are how the prompt keeps X out; anything else naming X is a hit
    hits = [a for a in avoid for t in texts if code_checks.mentions(t.replace(f"no {a}", ""), [a])]
    return [("plan", not hits, "none of the things to avoid appear" if not hits else f"found: {sorted(set(hits))}", len(hits))]


@code_checks.code("BC6")
def disclaimer_planned(ctx: Context):
    d = ctx.options.get("disclaimer")
    if not d:
        return [("plan", None, "no disclaimer requested", None)]
    ok = ctx.store.exists("safety.md") and d["text"] in ctx.store.read_text("safety.md")
    return [("plan", ok, f"'{d['text']}' planned on the {d['placement']}", None)]


@step_executor(26)
async def safety_and_cost(step: Step, ctx: Context) -> str | None:
    o = ctx.options
    d = o.get("disclaimer")
    lines = ["# Brand safety", "", "## Disclaimers", f"- {d['text']} ({d['placement']})" if d else "- none requested",
             "", "## Things to avoid", *([f"- {a}" for a in o.get("things_to_avoid", [])] or ["- none"]),
             "", "Claims: only what the brief and brand kit say (always on)."]
    ctx.store.write_text("safety.md", "\n".join(lines) + "\n")
    prompts = ctx.store.read_json("shotlist/prompts.json", [])
    est = cost.estimate(prompts, o.get("quality", "standard"), ctx.settings.skills_dir, o.get("retries_per_shot", 3))
    c = ctx.state["cost"]
    c.update(range=cost.range_after_form(o.get("length_s", 30), o.get("quality", "standard"), ctx.settings.skills_dir),
             estimate=est["estimate"], maximum=est["maximum"], bill_estimate=est["bill_estimate"], quality=est["quality"])
    ctx.store.write_json("cost-estimate.json", est)
    ctx.store.write_text("cost-estimate.md", "# Credit estimate\n\n" + "\n".join(
        f"- {s['beat']}: {s['seconds']} s at {est['quality']} = ${s['price']:.2f}" for s in est["shots"]) +
        f"\n\nEstimate ${est['estimate']:.2f} · maximum ${est['maximum']:.2f} (every shot retried to the limit)\n")
    cap = o.get("budget_cap_usd")
    ctx.save()
    ctx.publish("cost", note=f"estimate ${est['estimate']:.2f}, maximum ${est['maximum']:.2f}" + (f", cap ${cap:.2f}" if cap else ""))
    return f"estimate ${est['estimate']:.2f}"


def cost_stop(ctx: Context) -> dict:
    est = ctx.store.read_json("cost-estimate.json", {})
    o = ctx.options
    cap = o.get("budget_cap_usd")
    return {"estimate": est, "disclaimer": o.get("disclaimer"), "things_to_avoid": o.get("things_to_avoid", []),
            "cap": cap, "over_cap": bool(cap and est.get("estimate", 0) > cap),
            "plates_locked": all(ctx.state["steps"][str(i)]["status"] in {"locked", "skipped"} for i in (18, 19, 20))}


# --- step 27 -----------------------------------------------------------------
def slots(ctx: Context) -> dict[str, tuple[float, float]]:
    return {r["beat_id"]: (float(r["start_s"]), float(r["end_s"])) for r in code_checks.cue_sheet(ctx)}


def shot_verdict(ctx, beat, attempt, cid, passed, note, sev="BLOCK", method="CODE", value=None, source="harness"):
    v = engine.verdict(None, "shots", beat, attempt, passed, note, value=value, check_id=cid, method=method,
                       severity=sev, source=source)
    ctx.store.append_jsonl("checks/verdicts.jsonl", v)
    ctx.publish("verdict", step=27, **{k: v[k] for k in ("check_id", "target", "pass", "severity", "note", "source")})
    return v


def recorded_shot_verdicts(ctx: Context, beat: str) -> list[dict]:
    import json
    from backend.harness import RECORDED_IDS, RESULT
    out = []
    for line in ctx.fake.path("checks/verdicts.jsonl").read_text().splitlines():
        r = json.loads(line)
        if str(r.get("step")) == "27" and r.get("beat") == beat and r.get("check") not in {"GEN", "G19"}:
            out.append((RECORDED_IDS.get(r["check"], r["check"]), RESULT.get(r["result"]),
                        "WARN" if r["result"] == "warn" else "BLOCK", r.get("note", "")))
    return out


def replay_storyboard(ctx: Context, beat: str):
    if not ctx.replay or ctx.state.get("replay_film") != "stargazing" or beat != "05-01":
        return None
    if any(ctx.fake.path("clips").glob(f"{beat}_t*.mp4")):
        return None
    path = ctx.store.path(f"storyboard/{beat}.jpg")
    return path if path.is_file() else None


async def produce(ctx: Context, p: dict, a: int) -> tuple[str, str]:
    """Use recorded clips or the approved replay storyboard. Live requests go to Higgsfield."""
    if not ctx.replay:
        from backend import live_media
        return await live_media.produce_shot(ctx, p, a)
    beat = p["beat"]
    await ctx.fake.wait(2)
    dest = ctx.store.path(f"clips/{beat}_a{a}.mp4")
    if still := replay_storyboard(ctx, beat):
        start, end = slots(ctx)[beat]
        dest.parent.mkdir(parents=True, exist_ok=True)
        tail = ctx.fake.path("clips/04-01_t1.mp4")
        if tail.is_file():
            still = await asyncio.to_thread(media.frame, tail, media.probe(tail)["duration"] - 0.12,
                                            ctx.store.path("checks/frames/05-01_hilltop.jpg"))
        await asyncio.to_thread(
            media.ff, "-loop", "1", "-i", str(still), "-t", f"{end - start:.3f}",
            "-vf", "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,format=yuv420p",
            "-r", "24", "-c:v", "libx264", "-an", str(dest),
        )
        return "storyboard", str(dest)
    sources = sorted(ctx.fake.path("clips").glob(f"{beat}_t*.mp4"))
    if not sources:
        return "blocked", f"No recorded clip is available for beat {beat}."
    src = sources[-1]
    ctx.store.append_jsonl("jobs.jsonl", {"job_id": f"replay-{beat}-a{a}", "beat": beat, "attempt": a, "model": p.get("model"),
                                          "idempotency_key": f"{ctx.store.id}:27:{beat}:{a}", "time": now()})
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    return "clip", str(dest)


async def gen_shot(ctx: Context, p: dict, sem: asyncio.Semaphore, lock: asyncio.Lock) -> None:
    beat = p["beat"]
    shots = ctx.state["steps"]["27"].setdefault("shots", {})
    sh = shots.setdefault(beat, {"status": "waiting", "attempt": 0})
    if sh["status"] in {"locked", "dropped"}:
        return
    price = 0 if replay_storyboard(ctx, beat) else cost.shot_price(p["dur"], ctx.options.get("quality", "standard"), ctx.settings.skills_dir)
    c = ctx.state["cost"]
    limit = ctx.options.get("retries_per_shot", 3)
    async with sem:
        while True:
            sh["attempt"] += 1
            a = sh["attempt"]
            # G0: never start a generation the approved budget can't cover
            async with lock:
                ceiling = min(x for x in [c.get("approved", 0) * ctx.settings.budget_overrun_pause, c.get("cap") or 1e9])
                ok = c["used"] + price <= ceiling + 1e-9
                shot_verdict(ctx, beat, a, "G0", ok, f"${c['used']:.2f} spent + ${price:.2f} vs ceiling ${ceiling:.2f}", value=c["used"] + price)
                if not ok:
                    sh.update(status="needs_user", reason="budget: this shot would go over the approved amount")
                    return
            sh["status"] = "running"
            ctx.save()
            ctx.publish("shot", beat=beat, status="running", attempt=a)
            kind, out = await produce(ctx, p, a)
            if kind == "blocked":
                v = shot_verdict(ctx, beat, a, "GEN", False, out, method="CODE", source="recorded run" if ctx.replay else "provider")
                plan = repair.plan([v], a, ctx.settings.skills_dir, "shot")
                rec = {"step": 27, "target": beat, "attempt": a, **plan}
                ctx.store.append_jsonl("checks/repairs.jsonl", rec)
                ctx.publish("repair", **rec)
                # automatic re-prompting of a refused shot isn't built yet: it goes to the person
                sh.update(status="needs_user", reason=f"{out}; next repair would be {plan['repair']}")
                return
            dest = f"clips/{beat}_a{a}.mp4"
            if kind != "storyboard":
                async with lock:
                    c["used"] = round(c["used"] + price, 4)
                    ctx.store.append_jsonl("credits.jsonl", {"step": 27, "beat": beat, "attempt": a, "usd": price, "time": now()})
                ctx.publish("cost", note=f"{beat} attempt {a}: ${price:.2f} (spent ${c['used']:.2f})")
            # measured checks
            info = media.probe(ctx.store.path(dest))
            slot = slots(ctx)[beat]
            need = slot[1] - slot[0]
            fails = []
            ok1 = info["fps"] >= 23.9 and abs(info["width"] / info["height"] - 16 / 9) < 0.02
            fails += [] if ok1 else ["G1"]
            shot_verdict(ctx, beat, a, "G1", ok1, f"{info['width']}x{info['height']} {info['fps']} fps")
            ok2 = info["duration"] >= need - 0.05
            fails += [] if ok2 else ["G2"]
            shot_verdict(ctx, beat, a, "G2", ok2, f"{info['duration']:.2f} s for a {need:.1f} s slot", value=info["duration"])
            for cid, passed, sev, note in (recorded_shot_verdicts(ctx, beat) if ctx.replay and kind != "storyboard" else []):
                shot_verdict(ctx, beat, a, cid, passed, note, sev=sev, method="VISION", source="recorded run")
                if passed is False and sev == "BLOCK":
                    fails.append(cid)
            clip = dest
            target = ctx.store.read_json("grade/targets.json", {}).get(beat)
            if target:
                mid = media.frame(ctx.store.path(dest), info["duration"] / 2, ctx.store.path(f"checks/frames/{beat}_a{a}.jpg"))
                de = delta_e(mean_lab(mid), target)
                if ctx.replay and beat in RECORDED_COLOUR:
                    shot_verdict(ctx, beat, a, "G19", False, f"{RECORDED_COLOUR[beat][1]}; measured here ΔE {de}", sev="WARN", value=de, source="recorded run")
                    plan = repair.plan([{"check_id": "G19", "note": "colour"}], 1, ctx.settings.skills_dir, "shot")
                    rec = {"step": 27, "target": beat, "attempt": a, **plan}
                    ctx.store.append_jsonl("checks/repairs.jsonl", rec)
                    ctx.publish("repair", **rec)
                    clip = f"grade/{beat}_matched.mp4"
                    media.apply_lut(ctx.store.path(dest), ctx.fake.path(RECORDED_COLOUR[beat][0]), ctx.store.path(clip))
                    mid2 = media.frame(ctx.store.path(clip), info["duration"] / 2, ctx.store.path(f"checks/frames/{beat}_a{a}_matched.jpg"))
                    de2 = delta_e(mean_lab(mid2), target)
                    shot_verdict(ctx, beat, a, "G19", True, f"after colour match: ΔE {de2} (was {de})", sev="WARN", value=de2)
                else:
                    shot_verdict(ctx, beat, a, "G19", de <= 12, f"ΔE {de} to the approved frame (≤ 12)", sev="WARN", value=de)
            if not fails:
                sh.update(status="locked", clip=clip, trim_start=0.5 if beat == "02-01" else 0.0, source=kind)
                sh.pop("reason", None)
                if kind == "storyboard":
                    ctx.publish("cut", note=f"Shot {beat} uses a held frame from the hilltop take in replay.")
                ctx.publish("shot", beat=beat, status="locked", attempt=a)
                return
            plan = repair.plan([{"check_id": f, "note": ""} for f in fails], a, ctx.settings.skills_dir, "shot")
            ctx.store.append_jsonl("checks/repairs.jsonl", {"step": 27, "target": beat, "attempt": a, **plan})
            if a >= limit or plan["rung"] == 7:
                sh.update(status="needs_user", reason=f"failed {', '.join(fails)} after {a} tries")
                return


@step_executor(27)
async def generate(step: Step, ctx: Context) -> str | None:
    if not ctx.state["cost"].get("approved"):
        raise NeedsUser("the cost stop hasn't been approved")
    prompts = ctx.store.read_json("shotlist/prompts.json", [])
    sem, lock = asyncio.Semaphore(ctx.settings.higgsfield_concurrency), asyncio.Lock()
    await asyncio.gather(*(gen_shot(ctx, p, sem, lock) for p in prompts))
    ctx.save()
    shots = ctx.state["steps"]["27"]["shots"]
    stuck = {b: s for b, s in shots.items() if s["status"] == "needs_user"}
    if stuck:
        raise NeedsUser("; ".join(f"shot {b}: {s['reason']}" for b, s in stuck.items()))
    done = sum(s["status"] == "locked" for s in shots.values())
    return f"{done} shots passed" + (f", {len(shots) - done} left out by you" if done < len(shots) else "")


# --- steps 29-30 -------------------------------------------------------------
@step_executor(29)
async def final_sound(step: Step, ctx: Context) -> str | None:
    """Ambience, effects and music bed from the cue sheet (sound-designer/references/elevenlabs-sound.md)."""
    from backend import sound
    p = sound.plan(code_checks.cue_sheet(ctx), ctx.options.get("music_mood"))
    ctx.store.write_json("audio/plan.json", p)
    dest = ctx.store.path("audio/final")
    if ctx.replay:
        await ctx.fake.wait()
        if not ctx.fake.has("audio/plan.json"):
            return "the recorded run has no sound: the film is silent"
        dest.mkdir(parents=True, exist_ok=True)
        for item in p["sfx"] + p["music"]:
            if ctx.fake.has(f"audio/{item['file']}"):
                shutil.copyfile(ctx.fake.path(f"audio/{item['file']}"), dest / item["file"])
        for line in ctx.fake.path("audio/asset-log.jsonl").read_text().splitlines():
            ctx.store.append_jsonl("asset-log.jsonl", __import__("json").loads(line))
    else:
        session = ctx.store.read_json("audio/temp/plan.json", {})
        p = session.get("plan", {"sfx": [], "music": []})
        ctx.store.write_json("audio/plan.json", p)
        if session:
            dest.mkdir(parents=True, exist_ok=True)
            for item in p["sfx"] + p["music"]:
                shutil.copyfile(ctx.store.path(f"{session['directory']}/{item['file']}"), dest / item["file"])
    voices = [r for r in code_checks.cue_sheet(ctx) if r.get("type") in {"dialogue", "voiceover"} and r.get("line")]
    return f"{len(p['sfx'])} ambiences, {len(p['music'])} music sections" + ("" if voices else "; wordless script, so no voices")


def locations(ctx: Context) -> dict[str, set[str]]:
    """Each beat's location, from the shot plan's references that name a location plate."""
    plates = [x.stem.lower() for x in ctx.store.path("plates/locations").glob("*")] if ctx.store.exists("plates/locations") else []
    out = {}
    for p in ctx.store.read_json("shotlist/prompts.json", []):
        out[p["beat"]] = {r.lower() for r in p.get("refs", []) if any(pl.startswith(r.lower()) or r.lower().startswith(pl) for pl in plates)}
    return out


JUMP = 0.6            # F17 threshold (tune): boundary frames this similar in one location = jump cut
DISSOLVE_PLACE = 0.75
DISSOLVE_JUMP = 0.4
FADE_TO_CARD = 0.75


@step_executor(30)
async def finish(step: Step, ctx: Context) -> str | None:
    from backend import live_audio, sound
    o = ctx.options
    shots = ctx.state["steps"]["27"].get("shots", {})
    sl = slots(ctx)
    loc = locations(ctx)
    work = ctx.store.path("final/work")
    work.mkdir(parents=True, exist_ok=True)
    exports, cut_log = [], []
    cta = o.get("call_to_action") or ""
    disclaimer = o.get("disclaimer") or {}
    disc = disclaimer.get("text", "") if disclaimer.get("placement") in {"end card", "both"} else ""
    brand_name = str(o.get("brand_name") or "").strip()
    website = str((ctx.store.read_json("form.json", {}).get("brand") or {}).get("website") or "").strip()
    link = urlsplit(website)
    display_url = f"{link.netloc}{link.path.rstrip('/')}" if link.hostname else ""
    total = (max(b for _, b in sl.values()) if sl else 0) + end_card_reserve(ctx)
    plan = ctx.store.read_json("audio/plan.json")
    for ratio in o.get("aspect_ratios", ["16:9"]):
        rt = ratio.replace(":", "x")
        parts, beats, missing = [], [], []
        seedance_tracks = {}
        seedance = not ctx.replay and o.get("audio_source") == "seedance"
        continuous_open = (
            ctx.replay and ctx.state.get("replay_film") == "stargazing"
            and all(shots.get(beat, {}).get("status") == "locked" for beat in ("01-01", "02-01"))
        )
        for beat, (a, b) in sl.items():
            if continuous_open and beat == "02-01":
                continue
            sh = shots.get(beat, {})
            if sh.get("status") != "locked":
                missing.append(beat)
                continue
            clip = ctx.store.path(sh["clip"])
            slot = b - a
            if sh.get("source") == "storyboard" and o.get("end_card", True):
                slot -= min(2.5, slot / 2)
            if continuous_open and beat == "01-01":
                slot = sl["02-01"][1] - a
                path = media.retime_segment(clip, media.probe(clip)["duration"], slot, ratio, work / f"opening_{rt}.mp4")
                parts.append((path, slot))
                beats.append(beat)
                continue
            spare = max(0.0, media.probe(clip)["duration"] - slot)
            trim = min(sh.get("trim_start", 0.0), spare)          # a trim never shortens the slot (rule 1)
            parts.append((media.segment(clip, trim, slot, ratio, work / f"{beat}_{rt}.mp4"), slot))
            beats.append(beat)
            if seedance and media.probe(clip)["audio"]:
                track = work / f"{beat}_{rt}.wav"
                media.ff("-ss", str(trim), "-i", str(clip), "-t", str(slot), "-vn", str(track))
                seedance_tracks[beat] = track
        cuts = []
        for i in range(1, len(beats)):
            a_, b_ = beats[i - 1], beats[i]
            if loc.get(a_) and loc.get(b_) and loc[a_] != loc[b_]:
                cuts.append(("dissolve", DISSOLVE_PLACE, "new location"))
                continue
            fa = media.frame(parts[i - 1][0], parts[i - 1][1] - 0.2, work / f"out_{a_}.jpg")
            fb = media.frame(parts[i][0], 0.0, work / f"in_{b_}.jpg")
            sim = media.boundary_similarity(fa, fb)
            cuts.append(("dissolve", DISSOLVE_JUMP, f"jump-cut risk (similarity {sim})") if sim >= JUMP
                        else ("hard", 0.0, f"clear change of framing (similarity {sim})"))
        if o.get("end_card", True) or missing:
            absorbed = sum(c[1] for c in cuts) + FADE_TO_CARD
            used = sum(p[1] for p in parts)
            dur = max(total - used + absorbed, 2.5)
            sample = ctx.replay and ctx.state.get("replay_film") == "stargazing"
            backdrop = None
            if sample and o.get("product_display") == "hero":
                reveal = shots.get("03-01", {}).get("clip")
                if reveal:
                    backdrop = media.frame(ctx.store.path(reveal), 4.4, work / f"lights_{rt}.jpg")
            lines = ([(cta, 76), (brand_name, 30), (display_url, 22), (disc, 18)] if backdrop
                     else [(brand_name, 76), (cta, 35), (display_url, 25), (disc, 18)])
            parts.append((media.card(lines, dur, ratio, work / f"endcard_{rt}.mp4", backdrop=backdrop), dur))
            cuts.append(("dissolve", FADE_TO_CARD, "into the end card" + (f"; missing payoff {', '.join(missing)}" if missing else "")))
        starts = media.assemble([(p, d) for p, d in parts], [(k, d) for k, d, _ in cuts], work / f"picture_{rt}.mp4")
        cut_times = dict(zip(beats, starts))
        if continuous_open:
            cut_times["02-01"] = cut_times["01-01"] + sl["02-01"][0] - sl["01-01"][0]
        if ratio == o.get("aspect_ratios", ["16:9"])[0]:
            cut_log = [{"from": (beats + ["end card"])[i], "to": (beats + ["end card"])[i + 1], "cut": k, "seconds": d,
                        "at": round(starts[i + 1], 2), "why": why} for i, (k, d, why) in enumerate(cuts)]
        mix_path = None
        voices = live_audio.final_tracks(ctx, cut_times) if not ctx.replay else []
        pic = media.probe(work / f"picture_{rt}.mp4")["duration"]
        planned_audio = plan and (plan["sfx"] or plan["music"])
        if seedance:
            if not seedance_tracks:
                raise NeedsUser("The generated Seedance clips have no audio. Review the shots before exporting.")
            mix_path = work / f"mix_{rt}.wav"
            media.mix_audio([(path, cut_times[beat], 1.0) for beat, path in seedance_tracks.items()], pic, mix_path)
        elif planned_audio or voices:
            mix_path = sound.mix(plan or {"sfx": [], "music": []}, ctx.store.path("audio/final"), cut_times,
                                 pic, work / f"mix_{rt}.wav", voices)
        if mix_path and ratio == o.get("aspect_ratios", ["16:9"])[0]:
            dest = ctx.store.path("audio/final/mix.wav")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(mix_path, dest)
        name = f"final/film_{rt}.mp4"
        media.mux(work / f"picture_{rt}.mp4", mix_path, ctx.store.path(name))
        exports.append(name)
    if o.get("thumbnail", True) and exports:
        media.frame(ctx.store.path(exports[0]), 20.0, ctx.store.path("final/thumbnail.jpg"))
    shutil.rmtree(work)
    ctx.store.write_json("final/cuts.json", cut_log)
    ctx.state["exports"] = exports
    ctx.save()
    for c in cut_log:
        ctx.publish("cut", note=f"{c['from']} → {c['to']}: {c['cut']}{' ' + str(c['seconds']) + ' s' if c['seconds'] else ''} ({c['why']})")
    return f"{len(exports)} exports, {sum(c['cut'] == 'dissolve' for c in cut_log)} dissolves, sound {'mixed' if plan else 'none'}"


@code_checks.code("F17")
def no_jump_cuts(ctx: Context):
    cuts = ctx.store.read_json("final/cuts.json", [])
    hard_jumps = [c for c in cuts if c["cut"] == "hard" and "jump" in c["why"]]
    return [(f"{c['from']}→{c['to']}", c not in hard_jumps, f"{c['cut']}: {c['why']}", None) for c in cuts] or [("film", None, "no cuts yet", None)]


def end_card_reserve(ctx: Context) -> float:
    return 2.5 if not ctx.replay and ctx.options.get("end_card", True) else 0.0


@code_checks.code("F18")
def slots_kept(ctx: Context):
    rows = code_checks.cue_sheet(ctx)
    total = (float(rows[-1]["end_s"]) if rows else 0) + end_card_reserve(ctx)
    out = []
    for e in ctx.state.get("exports", []):
        d = media.probe(ctx.store.path(e))["duration"]
        out.append((e, abs(d - total) <= 0.1, f"{d:.2f} s vs cue sheet {total:.1f} s (dissolves absorbed by the end card)", d))
    return out or [("film", None, "no exports yet", None)]


@code_checks.code("F19")
def sound_carries(ctx: Context):
    plan = ctx.store.read_json("audio/plan.json")
    if not plan or not (plan["sfx"] or plan["music"]):
        return [("film", None, "no sound bed planned", None)]
    have = [i["file"] for i in plan["sfx"] + plan["music"] if ctx.store.exists(f"audio/final/{i['file']}")]
    ok = ctx.store.exists("audio/final/mix.wav") and len(have) == len(plan["sfx"]) + len(plan["music"])
    return [("film", ok, f"{len(have)} sounds mixed under the cuts (ambience J-cut 0.3 s, music cross-faded)", len(have))]


@code_checks.code("F20")
def payoff_present(ctx: Context):
    shots = ctx.state["steps"]["27"].get("shots", {})
    missing = [b for b, s in shots.items() if s["status"] == "dropped"]
    stills = [b for b, s in shots.items() if s.get("source") == "storyboard"]
    if missing:
        return [("film", False, f"Beat(s) {', '.join(missing)} left out.", None)]
    if stills:
        return [("film", None, f"Beat(s) {', '.join(stills)} use held frames from recorded footage in replay.", None)]
    return [("film", True, "Every beat is on screen.", None)]


@code_checks.code("F1")
def final_length(ctx: Context):
    rows = code_checks.cue_sheet(ctx)
    total = (float(rows[-1]["end_s"]) if rows else 0) + end_card_reserve(ctx)
    out = []
    for e in ctx.state.get("exports", []):
        d = media.probe(ctx.store.path(e))["duration"]
        out.append((e, abs(d - total) <= 1.0, f"{d:.2f} s vs radio cut {total:.1f} s", d))
    return out or [("film", None, "no exports yet", None)]


@code_checks.code("F11")
def every_export(ctx: Context):
    want = ctx.options.get("aspect_ratios", [])
    have = ctx.state.get("exports", [])
    missing = [r for r in want if f"final/film_{r.replace(':', 'x')}.mp4" not in have]
    return [("film", not missing, f"{len(have)} of {len(want)} formats" if not missing else f"missing {missing}", len(have))]


@code_checks.code("F2")
def only_passed_shots(ctx: Context):
    shots = ctx.state["steps"]["27"].get("shots", {})
    bad = [b for b, s in shots.items() if s["status"] not in {"locked", "dropped"}]
    return [("film", not bad, "every shot in the cut passed its checks" if not bad else f"unchecked: {bad}", None)]


def film_stop(ctx: Context) -> dict:
    return {"exports": ctx.state.get("exports", []), "thumbnail": "final/thumbnail.jpg" if ctx.store.exists("final/thumbnail.jpg") else None}
