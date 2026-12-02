"""Skills loader: a step's system prompt = its SKILL.md + listed skills' SKILL.md, in a fixed order.

The repo's skills are the source of truth; nothing from them is copied into code. The same
step always gets the identical prompt, so provider prompt caching applies.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from backend.registry import Step


@lru_cache(maxsize=64)
def _read(path: str) -> str:
    return Path(path).read_text()


def system_prompt(step: Step, skills_dir: Path) -> str:
    names = [n for n in [step.skill, *step.references] if n]
    parts = []
    for n in names:
        p = skills_dir / n / "SKILL.md"
        if not p.exists():
            raise FileNotFoundError(f"skill '{n}' has no SKILL.md")
        parts.append(f"<skill name=\"{n}\">\n{_read(str(p))}\n</skill>")
    return "\n\n".join(parts)
