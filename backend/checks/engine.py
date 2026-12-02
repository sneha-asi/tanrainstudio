"""Check engine (docs/lld.md §9). The check lists in skills/director-eye/checks/*.md are the source of truth.

Each table row becomes a CheckItem. CODE items with an implementation in code_checks run here;
TEXT and VISION items go to the LLM judge in live mode. In replay mode, items that need a model
take the verdict recorded in the test run when there is one, and otherwise say plainly that they
were not judged. HUMAN items are the brand's approvals.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from backend.store import now

METHOD = re.compile(r"^(CODE|TEXT|VISION|HUMAN)(\s*[+/]\s*(CODE|TEXT|VISION|HUMAN))*$")
ROW = re.compile(r"^\|\s*(?:\*\*)?([A-Z]{1,3}\d{1,2})(?:\*\*)?\s*\|")


@dataclass(frozen=True)
class CheckItem:
    id: str
    text: str
    method: str          # CODE, TEXT, VISION, HUMAN (or a combination like "TEXT + VISION")
    severity: str        # BLOCK or WARN
    section: str
    file: str

    @property
    def primary(self) -> str:
        return self.method.split()[0].split("/")[0]


@lru_cache(maxsize=32)
def parse(path: str) -> tuple[CheckItem, ...]:
    items, section = [], ""
    for line in Path(path).read_text().splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = ROW.match(line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        method = next((c for c in cells if METHOD.match(c)), None)
        sev = cells[-1] if cells[-1] in {"BLOCK", "WARN"} else None
        if method and sev:
            items.append(CheckItem(m.group(1), cells[1], method, sev, section, Path(path).name))
    return tuple(items)


def items_for(step_id: int, check_file: str, checks_dir: Path) -> list[CheckItem]:
    """Items for one step: sections named 'Step N' pick their step; files without step sections apply whole."""
    items = list(parse(str(checks_dir / check_file)))
    stepped = [i for i in items if re.match(r"Steps? \d", i.section)]
    if not stepped:
        # a section named after a step (e.g. look.md "Storyboard") belongs to that step only
        from backend.registry import BY_ID, STEPS
        named = {s.name: s.id for s in STEPS if s.check == check_file}
        own = BY_ID[step_id].name
        return [i for i in items if named.get(i.section, step_id) == step_id or i.section == own]
    def covers(section: str) -> bool:
        nums = [int(n) for n in re.findall(r"\d+", section.split("—")[0])]
        return step_id in nums or (len(nums) == 2 and nums[0] <= step_id <= nums[1])
    return [i for i in items if covers(i.section)]


def verdict(item: CheckItem | None, stage: str, target: str, attempt: int, passed: bool | None, note: str,
            value=None, threshold=None, check_id: str | None = None, method: str | None = None,
            severity: str | None = None, source: str = "harness") -> dict:
    return {"stage": stage, "target": target, "attempt": attempt, "check_id": check_id or item.id,
            "method": method or item.primary, "severity": severity or item.severity, "pass": passed,
            "value": value, "threshold": threshold, "note": note, "source": source, "time": now()}


def blocking_failures(verdicts: list[dict]) -> list[dict]:
    return [v for v in verdicts if v["severity"] == "BLOCK" and v["pass"] is False]
