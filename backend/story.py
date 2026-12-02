"""Steps 1 and 3 and the story stop (docs/brand-experience.md, story screen)."""
from __future__ import annotations

import json
import re

from backend.executors import Context, NeedsUser, step_executor
from backend.form import BrandForm, defaults_used
from backend.llm import AssistedOptions, Option, SocraticQuestions, mode_schema
from backend.registry import Step


def parse_concepts(md: str) -> list[dict]:
    """concepts.md -> concept cards. Reads the file the skill wrote; no content lives in code."""
    out = []
    for block in re.split(r"\n## ", "\n" + md)[1:]:
        head, _, body = block.partition("\n")
        m = re.match(r"Concept \d+\s*[—-]\s*(.+)", head.strip())
        if not m:
            continue
        field = lambda name: (re.search(rf"\*\*{name}[^*]*:\*\*\s*(.+)", body) or [None, ""])[1].strip()
        out.append({"title": m.group(1).strip(), "premise": field("Emotional premise"), "story": field("Story"),
                    "hook": field("Sweet moments") or field("Hook")})
    return out


@step_executor(1)
async def brief_intake(step: Step, ctx: Context) -> str | None:
    raw = ctx.store.read_json("form.json", {})
    try:
        form = BrandForm.model_validate(raw)
    except Exception as e:
        raise NeedsUser(f"the form is missing something: {e}")
    ctx.state["options"] = json.loads(form.options.model_dump_json())
    ctx.state["defaults_used"] = defaults_used(raw.get("options", {}))
    ctx.save()
    if ctx.replay:
        await ctx.fake.copy(ctx.store, step.replay)
        return f"{len(ctx.state['defaults_used'])} options left at their defaults"
    from backend import live
    return await live.run(step, ctx)


@step_executor(3)
async def concepts(step: Step, ctx: Context) -> str | None:
    mode = ctx.state.get("mode", "assisted")
    if ctx.replay:
        await ctx.fake.copy(ctx.store, step.replay)
        cards = parse_concepts(ctx.store.read_text("concepts.md"))
        result = mode_schema(mode).model_validate(
            {"options": [Option(**c, why_it_fits="").model_dump() for c in cards]} if mode == "assisted"
            else {"questions": ["Who is this film for, and what should they feel at the end?",
                                "What does the product do in the story: hero, in use, or barely seen?",
                                "Whose moment is it, and what changes for them?"]})
    else:
        from backend import live
        result = await live.creative(step, ctx, mode)
    ctx.store.write_json("concepts.json", result.model_dump())
    return f"{len(result.options)} concepts to choose from" if isinstance(result, AssistedOptions) \
        else f"{len(result.questions)} questions for you"


def before_approve(step: Step, ctx: Context, choice: str | None) -> None:
    """Story pick: the choice must be one the brand was offered (or their own, in Socratic mode)."""
    if step.id != 3:
        return
    offered = ctx.store.read_json("concepts.json", {})
    titles = [o["title"] for o in offered.get("options", [])]
    if titles and choice not in titles:
        raise ValueError(f"pick one of: {', '.join(titles)}")
    if not titles and not choice:
        raise ValueError("write your own concept: in Socratic mode the harness only asks questions")
    ctx.store.append_jsonl("decision-log.jsonl", {"step": 3, "decision": "concept", "mode": ctx.state.get("mode"),
                                                  "options_offered": titles, "chosen": choice, "author": "person"})


def story_stop(ctx: Context) -> dict:
    s = ctx.store
    concepts = s.read_json("concepts.json", {})
    script = s.read_text("script.md") if s.exists("script.md") else None
    scenes = []
    if s.exists("cue-sheet.csv"):
        import csv, io
        scenes = list(csv.DictReader(io.StringIO(s.read_text("cue-sheet.csv"))))
    picked = next((d["chosen"] for d in s.read_jsonl("decision-log.jsonl") if d.get("decision") == "concept"), None)
    return {"phase": "script" if script else "concept", "options": concepts.get("options", []),
            "questions": concepts.get("questions", []), "picked": picked, "script": script, "scenes": scenes}
