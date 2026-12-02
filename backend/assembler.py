"""PromptAssembler (docs/lld.md §8.2): locked text is never written by the model.

The final prompt = locked style prefix + the shot's variable text + allowed negatives, then
verified: the prefix and every character's locked wardrobe phrase must appear word for word
(checks B7, B8). Negatives that name a story element are dropped: even "no X" primes the model (SO2).
"""
from __future__ import annotations

import re

from backend.checks.code_checks import mentions, prefix_text, setups
from backend.executors import Context, NeedsUser


class LockedTextError(Exception):
    pass


def locked(ctx: Context) -> dict:
    lk = ctx.store.read_json("locked.json", {}) or {}
    if ctx.store.exists("style-prefix.md"):
        lk["style_prefix"] = prefix_text(ctx.store.read_text("style-prefix.md"))
    return lk


def characters_in(shot: dict, lk: dict) -> list[str]:
    return [c for c in lk.get("wardrobe", {}) if any(r.upper().startswith(c) for r in shot.get("refs", []))]


def assemble(shot: dict, ctx: Context) -> str:
    lk = locked(ctx)
    els = setups(ctx)
    neg = [n.strip() for n in re.split(r",\s*", lk.get("negatives", "")) if n.strip()]
    neg = [n for n in neg if not any(mentions(n, e["keywords"]) for e in els)]
    avoid = [a for a in ctx.options.get("things_to_avoid", []) if a]
    tail = ", ".join(neg + [f"no {a}" for a in avoid])
    action = shot["action"].strip()
    for c, old_list in lk.get("wardrobe_history", {}).items():   # a changed locked phrase replaces the old one
        for old in old_list:
            action = action.replace(old, lk["wardrobe"][c])
    parts = [lk.get("style_prefix", ""), action, (tail[0].upper() + tail[1:] + ".") if tail else ""]
    prompt = " ".join(p for p in parts if p)
    verify(prompt, shot, lk)
    return prompt


def verify(prompt: str, shot: dict, lk: dict) -> None:
    if lk.get("style_prefix") and lk["style_prefix"] not in prompt:
        raise LockedTextError(f"{shot['beat']}: style prefix not word for word (B7)")
    for c in characters_in(shot, lk):
        if lk["wardrobe"][c] not in prompt:
            raise LockedTextError(f"{shot['beat']}: {c}'s locked wardrobe phrase changed or missing (B8)")


def assemble_all(ctx: Context) -> list[dict]:
    shots = ctx.store.read_json("shotlist/shots.json", [])
    out = []
    for s in shots:
        try:
            p = assemble(s, ctx)
        except LockedTextError as e:
            raise NeedsUser(str(e))
        out.append({"beat": s["beat"], "dur": s["dur"], "refs": s.get("refs", []), "model": s.get("model"), "prompt": p})
    ctx.store.write_json("shotlist/prompts.json", out)
    return out
