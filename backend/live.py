"""Live mode: steps run through the real LLM with the step's skill as the system prompt.

Generic LLM step: the input artifacts go in, the step's output files come back as structured
output and are written to the film folder. Image, video and sound steps have their own executors.
"""
from __future__ import annotations

from pydantic import BaseModel

from backend.executors import Context, NeedsUser
from backend.llm import Refused, parse_for_mode, provider
from backend.registry import BY_ID, Step
from backend.skills import system_prompt
from backend.guardrails import FAIRNESS_RULE


class Files(BaseModel):
    class F(BaseModel):
        path: str
        content: str
    files: list[F]


def inputs_text(step: Step, ctx: Context) -> list[dict]:
    parts = [{"type": "text", "text": f"Brand form:\n{ctx.store.read_text('form.json')}"}]
    seen = set()
    for a in step.after:
        for rel in BY_ID[a].outputs:
            if rel in seen or rel.endswith("/") or not ctx.store.exists(rel):
                continue
            seen.add(rel)
            parts.append({"type": "text", "text": f"<file path=\"{rel}\">\n{ctx.store.read_text(rel)}\n</file>"})
    for d in ctx.store.read_jsonl("decision-log.jsonl"):
        parts.append({"type": "text", "text": f"Decision by the person: {d}"})
    comment = ctx.state["steps"][str(step.id)].get("comment")
    if comment:
        parts.append({"type": "text", "text": f"The brand asked for changes: {comment}"})
    return parts


async def run(step: Step, ctx: Context) -> str | None:
    if step.kind == "image":
        from backend import live_media
        return await live_media.images(step, ctx)
    if step.kind not in {"llm", "web"}:
        raise NeedsUser(f"live {step.kind} steps need their provider key; see the README")
    want = [o for o in step.outputs if not o.endswith("/")]
    instruction = (f"Do step {step.id} ({step.name}) of the pipeline for this film. Write these files: {want}. "
                   f"Mode: {ctx.state.get('mode')}. Use only facts from the form, the brand kit and the files given; "
                   "if something is missing, say so in the file instead of inventing it. " + FAIRNESS_RULE)
    try:
        out = await provider(ctx.settings).parse(system_prompt(step, ctx.settings.skills_dir),
                                                 inputs_text(step, ctx) + [{"type": "text", "text": instruction}], Files)
    except Refused as e:
        raise NeedsUser(str(e))
    for f in out.files:
        if f.path in want or any(f.path.startswith(o) for o in step.outputs if o.endswith("/")):
            ctx.store.write_text(f.path, f.content)
    return None


async def creative(step: Step, ctx: Context, mode: str):
    try:
        return await parse_for_mode(provider(ctx.settings), system_prompt(step, ctx.settings.skills_dir),
                                    inputs_text(step, ctx), mode)
    except Refused as e:
        raise NeedsUser(str(e))
