"""CODE check items keyed by ID. Each takes the Context and returns verdict tuples (target, pass, note, value).

Thresholds are the calibrated defaults from the check files. Items needing the face/OCR models
(S1-S3, G3-G5, S21, G18) wrap skills/director-eye/tools when those libraries are installed
(`make setup-checks`); otherwise they are left to the recorded run in replay.
"""
from __future__ import annotations

import csv
import io
import json
import re
import subprocess

from backend.executors import Context

Result = list[tuple[str, bool | None, str, object]]
CODE: dict[str, callable] = {}


def code(*ids):
    def deco(fn):
        for i in ids:
            CODE[i] = fn
        return fn
    return deco


def cue_sheet(ctx: Context) -> list[dict]:
    return list(csv.DictReader(io.StringIO(ctx.store.read_text("cue-sheet.csv")))) if ctx.store.exists("cue-sheet.csv") else []


def setups(ctx: Context) -> list[dict]:
    if not ctx.store.exists("setups.csv"):
        return []
    rows = csv.DictReader(io.StringIO(ctx.store.read_text("setups.csv")))
    return [dict(r, keywords=[k.strip() for k in r["keywords"].split(";") if k.strip()]) for r in rows]


def beat_key(b: str) -> tuple:
    return tuple(int(x) for x in b.split("-"))


def mentions(text: str, kws: list[str]) -> list[str]:
    return [k for k in kws if re.search(r"\b" + re.escape(k) + r"\b", text, re.I)]


@code("BR2")
def length_and_ratios(ctx: Context) -> Result:
    o = ctx.options
    ok = 0 < o.get("length_s", 0) <= 60
    return [("brief", ok, f"{o.get('length_s')} s (max 60), ratios {o.get('aspect_ratios')}", o.get("length_s"))]


@code("BR5")
def defaults_recorded(ctx: Context) -> Result:
    d = ctx.state.get("defaults_used")
    return [("brief", d is not None, f"{len(d or [])} options left at their defaults, shown to the brand", None)]


@code("CO1")
def concept_count(ctx: Context) -> Result:
    c = ctx.store.read_json("concepts.json", {})
    if "questions" in c:
        return [("concepts", None, "Socratic mode: the person writes the concept", None)]
    n = len(c.get("options", []))
    return [("concepts", 2 <= n <= 3, f"{n} concepts", n)]


@code("R1", "ST9")
def cue_complete(ctx: Context) -> Result:
    rows = cue_sheet(ctx)
    if not rows:
        return [("cue-sheet", None, "no cue sheet yet", None)]
    ok = all(r.get("beat_id") and r.get("start_s") and r.get("end_s") for r in rows)
    return [("cue-sheet", ok, f"{len(rows)} beats, every one timed", len(rows))]


@code("R2")
def cue_contiguous(ctx: Context) -> Result:
    rows = cue_sheet(ctx)
    gaps = [r["beat_id"] for a, r in zip(rows, rows[1:]) if abs(float(a["end_s"]) - float(r["start_s"])) > 0.01]
    return [("cue-sheet", not gaps and bool(rows), "no gaps or overlaps" if not gaps else f"gap or overlap before {gaps}", len(gaps))]


@code("R5", "ST10")
def total_length(ctx: Context) -> Result:
    rows = cue_sheet(ctx)
    if not rows:
        return [("cue-sheet", None, "no cue sheet yet", None)]
    total = float(rows[-1]["end_s"])
    target = ctx.options.get("length_s", 60)
    return [("film", total <= min(target, 60) + 0.5, f"{total:.1f} s vs target {target} s (max 60)", total)]


@code("SO1")
def setups_register(ctx: Context) -> Result:
    beats = {r["beat_id"] for r in cue_sheet(ctx)}
    els = setups(ctx)
    bad = [e["element"] for e in els if e["intro_beat"] not in beats]
    return [("setups.csv", bool(els) and not bad, f"{len(els)} setups, intro beats exist" if not bad else f"unknown intro beat: {bad}", len(els))]


@code("M11")
def prefix_names_no_story_object(ctx: Context) -> Result:
    if not ctx.store.exists("style-prefix.md"):
        return [("style-prefix", None, "no style prefix yet", None)]
    text = prefix_text(ctx.store.read_text("style-prefix.md"))
    hits = [(e["element"], h) for e in setups(ctx) if (h := mentions(text, e["keywords"]))]
    if hits:
        return [("style-prefix", False, "; ".join(f"names '{el}' ({', '.join(h)}), which first appears later: it would leak into every earlier shot" for el, h in hits), len(hits))]
    return [("style-prefix", True, "describes light and look only", 0)]


@code("SB1", "SB2")
def storyboard_beats(ctx: Context) -> Result:
    beats = [r["beat_id"] for r in cue_sheet(ctx)]
    have = {p.stem for p in ctx.store.path("storyboard").glob("*.jpg")} if ctx.store.exists("storyboard") else set()
    missing = [b for b in beats if b not in have]
    return [("storyboard", not missing and bool(beats), f"one frame for each of {len(beats)} beats" if not missing else f"missing frames: {missing}", len(have))]


@code("SO2", "B16")
def story_order_lint(ctx: Context) -> Result:
    # the assembled prompts are what gets sent; lint those (the raw shot list as a fallback)
    shots = ctx.store.read_json("shotlist/prompts.json", None) or ctx.store.read_json("shotlist/shots.json", [])
    if not shots:
        return [("shot-plan", None, "no shot prompts yet", None)]
    out = []
    for s in shots:
        prompt = s.get("prompt") or s.get("body", {}).get("prompt", "")
        early = [(e["element"], h) for e in setups(ctx) if beat_key(s["beat"]) < beat_key(e["intro_beat"])
                 and (h := mentions(prompt, e["keywords"]))]
        out.append((s["beat"], not early, "; ".join(f"names '{el}' ({', '.join(h)}) before its beat" for el, h in early)
                    or "no element appears before its beat", len(early)))
    return out


def prefix_text(md: str) -> str:
    """The locked prefix itself: the paragraph(s) after the heading, without notes like 'Arc:'."""
    paras = [p.strip() for p in md.split("\n\n") if p.strip() and not p.startswith("#")]
    return "\n\n".join(p for p in paras if not re.match(r"^(Arc|Note)s?:", p))


def ffprobe(path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
                          "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def run(item_id: str, ctx: Context) -> Result | None:
    fn = CODE.get(item_id)
    return fn(ctx) if fn else None
