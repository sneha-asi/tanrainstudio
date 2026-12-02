"""Changes after approval (docs/lld.md §7, §10): preview what re-runs and what it costs, then apply.

A character change touches that character's wardrobe, their reference images, the prompts, the
shots they appear in, and the finish. Shots without them keep their approved clips.
"""
from __future__ import annotations

from backend import cost
from backend.executors import Context
from backend.registry import BY_ID
from backend.store import now

DONE = {"locked", "skipped"}


def affected(ctx: Context, change: dict) -> dict:
    if change.get("kind") != "character":
        raise ValueError("only character changes are supported in v1")
    name = change["name"].upper()
    wardrobe = (ctx.store.read_json("locked.json", {}) or {}).get("wardrobe", {})
    if name not in wardrobe:
        raise ValueError(f"no character called {name}; characters: {', '.join(wardrobe)}")
    prompts = ctx.store.read_json("shotlist/prompts.json", [])
    shots = [p["beat"] for p in prompts if any(r.upper().startswith(name) for r in p.get("refs", []))]
    shot_state = ctx.state["steps"]["27"].get("shots", {})
    shots = [b for b in shots if shot_state.get(b, {}).get("status") != "dropped"]
    q = ctx.options.get("quality", "standard")
    price = round(sum(cost.shot_price(p["dur"], q, ctx.settings.skills_dir) for p in prompts if p["beat"] in shots and shot_state.get(p["beat"], {}).get("source") != "storyboard"), 2)
    steps = [15, 18, 23, 27, 30]  # wardrobe, their plates, prompts, their shots, finish
    return {"character": name, "steps": [{"id": i, "name": BY_ID[i].name} for i in steps], "shots": shots,
            "unchanged_shots": [p["beat"] for p in prompts if p["beat"] not in shots], "cost": price}


def apply(ctx: Context, change: dict) -> dict:
    a = affected(ctx, change)
    name, text = a["character"], change["text"].strip()
    lk = ctx.store.read_json("locked.json")
    lk.setdefault("wardrobe_history", {}).setdefault(name, []).append(lk["wardrobe"][name])
    lk["wardrobe"][name] = text                       # the person's own words, pasted as given
    ctx.store.write_json("locked.json", lk)
    ctx.store.append_jsonl("decision-log.jsonl", {"step": 15, "decision": f"change {name}'s locked wardrobe", "chosen": text,
                                                  "previewed_cost": a["cost"], "reruns": a["shots"], "author": "person",
                                                  "approved_by": "person", "timestamp": now()})
    locks = ctx.state["locks"]
    locks["locked.json"] = __import__("backend.store", fromlist=["sha256"]).sha256(ctx.store.path("locked.json"))
    for rel in [r for r in locks if r.startswith(("shotlist/", "final/"))]:
        locks.pop(rel)
    ctx.state["steps"]["15"].update(status="locked", note=f"{name}'s wardrobe changed by you")
    for sid in (18, 23, 30):
        ctx.state["steps"][str(sid)].update(status="stale", note=f"{name} changed")
    st27 = ctx.state["steps"]["27"]
    st27.update(status="stale", note=f"re-filming {len(a['shots'])} shot(s) with {name}")
    for b in a["shots"]:
        if b in st27.get("shots", {}):
            st27["shots"][b]["status"] = "waiting"
    c = ctx.state["cost"]
    c["approved"] = round(c.get("approved", 0) + a["cost"], 2)  # the brand approved this extra spend with the change
    ctx.save()
    return a
