"""Live mode: steps run through the real LLM with the step's skill as the system prompt.

Generic LLM step: the input artifacts go in, the step's output files come back as structured
output and are written to the film folder. Image, video and sound steps have their own executors.
"""
from __future__ import annotations

from pathlib import Path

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
            if rel in seen or Path(rel).suffix not in {".md", ".csv", ".json", ".txt"} or not ctx.store.exists(rel):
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
    if step.id in {7, 8, 9, 28}:
        from backend import live_audio
        if step.id in {7, 28}:
            if ctx.options.get("audio_source") == "seedance":
                return "Voice will be generated with the video."
            return await live_audio.voices(ctx, final=step.id == 28)
        if step.id == 9:
            return live_audio.radio_cut(ctx)
        return await live_audio.temp_sound(ctx)
    if step.kind == "image":
        from backend import live_media
        return await live_media.images(step, ctx)
    if step.kind not in {"llm", "web"}:
        raise NeedsUser(f"live {step.kind} steps need their provider key; see the README")
    want = [o for o in step.outputs if not o.endswith("/")]
    instruction = (f"Do step {step.id} ({step.name}) of the pipeline for this film. Write these files: {want}. "
                   f"Mode: {ctx.state.get('mode')}. Use only facts from the form, the brand kit and the files given; "
                   "if something is missing, say so in the file instead of inventing it. " + FAIRNESS_RULE)
    if step.id == 16:
        instruction += (
            " Also write characters/<speaker_slug>/acting-profile.md for every speaker, including Narrator"
            " if there is a voiceover. Use lowercase names and underscores for spaces."
            ' Include a section named "## Voice prompt — LOCKED, paste verbatim" and an EN: "<voice prompt>" line.'
        )
    if step.id == 6:
        instruction += (
            " For line-timing.md use the columns Beat ID | Scene | Type | Character | What | Est. s | Sound notes."
            " Use only approved sound direction in Sound notes. Use numeric scene-beat IDs, numeric seconds, and type dialogue for spoken lines."
            " Copy exact dialogue into What and use the speaker's name in Character."
            " Reserve 2.5 seconds from the requested length when an end card is enabled."
        )
    try:
        out = await provider(ctx.settings).parse(system_prompt(step, ctx.settings.skills_dir),
                                                 inputs_text(step, ctx) + [{"type": "text", "text": instruction}], Files)
    except Refused as e:
        raise NeedsUser(str(e))
    for f in out.files:
        if step.id == 16 and f.path.startswith("characters/") and f.path.endswith("/acting-profile.md"):
            path = Path(f.path)
            if len(path.parts) == 3 and path.parts[1] not in {".", ".."}:
                ctx.store.write_text(f.path, f.content)
            continue
        if step.id == 16 and f.path != "characters/acting.md":
            continue
        if f.path in want or any(f.path.startswith(o) for o in step.outputs if o.endswith("/")):
            ctx.store.write_text(f.path, f.content)
    return None


async def creative(step: Step, ctx: Context, mode: str):
    try:
        return await parse_for_mode(provider(ctx.settings), system_prompt(step, ctx.settings.skills_dir),
                                    inputs_text(step, ctx), mode)
    except Refused as e:
        raise NeedsUser(str(e))
