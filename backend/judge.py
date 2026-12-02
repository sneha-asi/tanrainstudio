"""TEXT and VISION check items through the LLM (live mode): one verdict per item, never a guess."""
from __future__ import annotations

from backend.checks import engine
from backend.executors import Context
from backend.live import inputs_text
from backend.llm import Refused, Verdicts, provider
from backend.registry import Step


async def judge(step: Step, ctx: Context, item: engine.CheckItem, attempt: int) -> list[dict]:
    system = ("You are director-eye, the checker. Judge one check item against the files given. "
              "Answer passed=true/false, or null if the files don't let you tell. Never invent evidence.")
    content = inputs_text(step, ctx) + [{"type": "text", "text": f"Check {item.id} ({item.method}, {item.severity}): {item.text}"}]
    try:
        out = await provider(ctx.settings).parse(system, content, Verdicts, effort="low")
    except Refused as e:
        return [engine.verdict(item, step.stage, step.name, attempt, None, f"not judged: {e}")]
    return [engine.verdict(item, step.stage, step.name, attempt, v.passed, v.note) for v in out.verdicts[:1]]
