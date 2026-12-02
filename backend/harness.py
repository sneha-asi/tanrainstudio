"""Checks and repairs after every step, plus the look stops (docs/lld.md §7-9, brand-experience.md).

check_and_repair runs the step's check list, logs every verdict, and on a BLOCK failure asks
ShotDoctor for the cheapest repair, applies it and re-checks, up to the retry limit.
"""
from __future__ import annotations

import re

from backend import repair
from backend.checks import code_checks, engine
from backend.colour import mean_lab
from backend.executors import Context, NeedsUser
from backend.registry import BY_ID, Step

# The recorded run named some checks by area before the check lists got their IDs; this maps them.
RECORDED_IDS = {"P-face": "S1", "P-wardrobe": "S12", "P-location": "SO3", "P-prop": "S16", "SH-identity": "G3",
                "SH-artifact": "G11", "SH-wardrobe": "G8", "SH-action": "SO5", "ST-continuity": "SO3",
                "CH-draft": "S1"}
RESULT = {"pass": True, "warn": True, "fail": False, "blocked": False, "n/a": None}
STAGE = {"brief": "brief", "story": "story", "timing": "radio-cut", "look": "look", "characters": "characters",
         "plates": "plates", "shots": "shot-plan", "generate": "shots", "finish": "final-cut"}


def recorded(ctx: Context, step: Step, attempt: int) -> list[dict]:
    """Verdicts the test run recorded for this step and attempt (replay only)."""
    if not ctx.fake or not ctx.fake.has("checks/verdicts.jsonl"):
        return []
    import json
    out = []
    for line in ctx.fake.path("checks/verdicts.jsonl").read_text().splitlines():
        r = json.loads(line)
        rid = r.get("check_id") or r.get("check")
        rstep = int(r.get("step", 0) or 0)
        if rid == "P-prop":
            rstep = 20
        if rstep != step.id or int(r.get("attempt", 1)) != attempt or step.id == 27:
            continue
        res = r.get("result")
        passed = r["pass"] if "pass" in r else RESULT.get(res)
        sev = "WARN" if res == "warn" else r.get("severity", "BLOCK")
        cid = RECORDED_IDS.get(rid, rid)
        if rid == "P-prop" and re.search(r"text|'15 cm'", r.get("note", "")):
            cid = "S21"
        out.append(engine.verdict(None, STAGE[step.stage], r.get("target") or r.get("beat") or step.name, attempt,
                                  passed, r.get("note", ""), check_id=cid, method=r.get("method", "VISION"),
                                  severity=sev, source="recorded run"))
    return out


class Hooks:
    def __init__(self):
        from backend import production
        self.stops = {"moodboard": moodboard_stop, "storyboard": storyboard_stop, "cost": production.cost_stop,
                      "film": production.film_stop}

    async def run_checks(self, step: Step, ctx: Context, attempt: int) -> list[dict]:
        if not step.check or step.id == 27:   # step 27 checks each shot as it lands (production.py)
            return []
        stage = STAGE[step.stage]
        items = engine.items_for(step.id, step.check, ctx.settings.skills_dir / "director-eye" / "checks")
        rec = recorded(ctx, step, attempt) if ctx.replay else []
        rec_ids = {v["check_id"] for v in rec}
        verdicts, unjudged = list(rec), 0
        for it in items:
            if it.primary == "HUMAN" or it.id in rec_ids:
                continue
            res = code_checks.run(it.id, ctx) if it.primary == "CODE" else None
            if res is not None:
                verdicts += [engine.verdict(it, stage, t, attempt, p, n, value=v) for t, p, n, v in res]
            elif not ctx.replay:
                from backend import judge
                verdicts += await judge.judge(step, ctx, it, attempt)
            else:
                unjudged += 1
        for v in verdicts:
            ctx.store.append_jsonl("checks/verdicts.jsonl", v)
            if v["pass"] is not None:
                ctx.publish("verdict", step=step.id, **{k: v[k] for k in ("check_id", "target", "pass", "severity", "note", "source")})
        if unjudged:
            ctx.publish("verdict_summary", step=step.id, note=f"{unjudged} judgement checks run by the language model in live mode")
        return verdicts

    async def check_and_repair(self, step: Step, ctx: Context) -> tuple[bool, str | None]:
        st = ctx.state["steps"][str(step.id)]
        limit = ctx.options.get("retries_per_shot", ctx.settings.max_attempts_per_shot)
        attempt, tries, last = 1, 0, None
        while True:
            st["check_attempt"] = attempt
            failed = engine.blocking_failures(await self.run_checks(step, ctx, attempt))
            if not failed:
                st.pop("issue", None)
                return True, None
            asset = "plate" if step.stage == "plates" else "shot"
            # a new failure class starts again at its own first rung
            cls_now = repair.classify(failed[0]["check_id"], ctx.settings.skills_dir, failed[0].get("note", ""))
            tries = tries + 1 if cls_now == last else 1
            last = cls_now
            p = repair.plan(failed, tries, ctx.settings.skills_dir, asset)
            rec = {"step": step.id, "target": failed[0]["target"], "attempt": attempt, **p}
            ctx.store.append_jsonl("checks/repairs.jsonl", rec)
            ctx.publish("repair", **rec)
            if p["rung"] == 7 or attempt >= limit:
                if step.approval:  # the person decides at this step's stop
                    st["issue"] = p
                    return True, None
                return False, f"{p['note'] or p['because']} — {'tried ' + str(attempt) + ' times' if attempt >= limit else 'only you can change this'}"
            await self.apply(step, ctx, p, attempt)
            attempt += 1

    async def apply(self, step: Step, ctx: Context, p: dict, attempt: int) -> None:
        """Replay: the next recorded attempt is the repaired one. Live: re-run the step with the repair note."""
        if ctx.replay:
            if not recorded(ctx, step, attempt + 1):
                raise NeedsUser(f"the recorded run has no repair for {p['because']}: {p['note']}")
            await ctx.fake.wait()
            return
        ctx.state["steps"][str(step.id)]["comment"] = f"Repair ({p['repair']}) for {p['because']}: {p['note']}"
        from backend import executors
        await executors.run_step(step, ctx)

    def before_approve(self, step: Step, ctx: Context, choice: str | None) -> None:
        issue = ctx.state["steps"][str(step.id)].get("issue")
        if step.id == 12 and issue and choice == "fix":
            ctx.store.write_text("style-prefix.md", suggested_prefix(ctx))
        if step.id == 26:
            c = ctx.state["cost"]
            c["approved"] = c.get("estimate")
            ctx.save()
        if step.id == 13:
            targets = {f.stem: mean_lab(f) for f in sorted(ctx.store.path("storyboard").glob("*.jpg"))}
            ctx.store.write_json("grade/targets.json", targets)


def suggested_prefix(ctx: Context) -> str:
    """M11 fix: drop the clauses that name a story object; the brand sees it and decides."""
    md = ctx.store.read_text("style-prefix.md")
    text = code_checks.prefix_text(md)
    els = code_checks.setups(ctx)
    clauses = re.split(r"(?<=[,.])\s+", text)
    kept = [c for c in clauses if not any(code_checks.mentions(c, e["keywords"]) for e in els)]
    fixed = " ".join(kept).rstrip(", ")
    fixed = fixed if fixed.endswith(".") else fixed + "."
    return md.replace(text, fixed)


def moodboard_stop(ctx: Context) -> dict:
    s = ctx.store
    looks = []
    if s.exists("boards/look-options.md"):
        for block in re.split(r"\n## ", "\n" + s.read_text("boards/look-options.md"))[1:]:
            head, _, body = block.partition("\n")
            if head.startswith("Look"):
                looks.append({"title": head.strip(), "text": body.strip()})
    issue = ctx.state["steps"]["12"].get("issue")
    return {"looks": looks, "boards": [f for f in s.files() if f.startswith("boards/") and f.endswith(".jpg")],
            "style_prefix": code_checks.prefix_text(s.read_text("style-prefix.md")) if s.exists("style-prefix.md") else None,
            "issue": issue, "suggested_prefix": code_checks.prefix_text(suggested_prefix(ctx)) if issue else None}


def storyboard_stop(ctx: Context) -> dict:
    rows = code_checks.cue_sheet(ctx)
    return {"frames": [{"beat": r["beat_id"], "start": r["start_s"], "end": r["end_s"], "notes": r["notes"],
                        "image": f"storyboard/{r['beat_id']}.jpg"} for r in rows]}
