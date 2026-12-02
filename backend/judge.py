"""TEXT and VISION check items through the LLM (live mode): one verdict per item, never a guess."""
from __future__ import annotations

import base64
from pathlib import Path

from backend.checks import engine
from backend.executors import Context
from backend.live import inputs_text
from backend.llm import Refused, Verdicts, provider
from backend.registry import BY_ID, Step


def vision_inputs(step: Step, ctx: Context) -> list[dict]:
    formats = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
    relevant = [rel for stage in [step, *(BY_ID[i] for i in step.after)] for rel in stage.outputs]
    images = [rel for rel in ctx.store.files()
              if Path(rel).suffix.lower() in formats
              and any(rel == artifact or (artifact.endswith("/") and rel.startswith(artifact)) for artifact in relevant)]
    parts = []
    for rel in images[:12]:
        mimetype = formats[Path(rel).suffix.lower()]
        path = ctx.store.path(rel)
        if path.stat().st_size > 5_000_000:
            continue
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        parts.extend([{"type": "text", "text": f"Image artifact: {rel}"},
                      {"type": "image", "url": f"data:{mimetype};base64,{encoded}"}])
    return parts


async def judge(step: Step, ctx: Context, item: engine.CheckItem, attempt: int) -> list[dict]:
    system = ("You are director-eye, the checker. Judge one check item against the files given. "
              "Answer passed=true/false, or null if the files don't let you tell. Never invent evidence.")
    content = inputs_text(step, ctx) + [{"type": "text", "text": f"Check {item.id} ({item.method}, {item.severity}): {item.text}"}]
    if item.primary == "VISION":
        images = vision_inputs(step, ctx)
        if not images:
            return [engine.verdict(item, step.stage, step.name, attempt, None, "No image evidence was available.")]
        content.extend(images)
    try:
        out = await provider(ctx.settings).parse(system, content, Verdicts, effort="low")
    except Refused as e:
        return [engine.verdict(item, step.stage, step.name, attempt, None, f"not judged: {e}")]
    verdict = next((v for v in out.verdicts if v.check_id == item.id), None)
    return [engine.verdict(item, step.stage, step.name, attempt,
                           verdict.passed if verdict else None,
                           verdict.note if verdict else "No matching verdict was returned.")]
