"""ShotDoctor (docs/lld.md §9, skills/shot-doctor): failed check -> failure class -> cheapest repair rung.

The classes, their check IDs and the rung order are read from
skills/shot-doctor/references/failure-taxonomy.md, so changing the skill changes the choice.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

RUNG_NAMES = {1: "trim", 2: "colour match", 3: "image edit", 4: "reference swap", 5: "prompt repair",
              6: "split the shot", 7: "ask the person"}


def _table(md: str, header: str) -> list[list[str]]:
    lines = md.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(header))
    rows = []
    for l in lines[start + 2:]:
        if not l.startswith("|"):
            break
        rows.append([c.strip() for c in l.strip().strip("|").split("|")])
    return rows


def _expand(ids: str) -> set[str]:
    out = set()
    for part in re.split(r",\s*", ids):
        m = re.match(r"([A-Z]+)(\d+)\s*[–-]\s*([A-Z]+)?(\d+)", part)
        if m:
            out |= {f"{m.group(1)}{n}" for n in range(int(m.group(2)), int(m.group(4)) + 1)}
        else:
            out |= set(re.findall(r"[A-Z]+\d+", part))
    return out


@dataclass(frozen=True)
class Taxonomy:
    classes: dict[str, set[str]]           # class -> check IDs
    first: dict[str, str]                  # class -> first-rung text
    again: dict[str, str]                  # class -> if-it-fails-again text


@lru_cache(maxsize=4)
def taxonomy(skills_dir: str) -> Taxonomy:
    md = (Path(skills_dir) / "shot-doctor" / "references" / "failure-taxonomy.md").read_text()
    classes = {}
    for row in _table(md, "| Class | Typical check IDs"):
        name = re.sub(r"\*\*(.+?)\*\*.*", r"\1", row[0]).strip()
        classes[name] = _expand(row[1])
    first, again = {}, {}
    for row in _table(md, "| Class | First rung"):
        first[row[0]], again[row[0]] = row[1], row[2]
    return Taxonomy(classes, first, again)


def classify(check_id: str, skills_dir: Path, note: str = "") -> str:
    t = taxonomy(str(skills_dir))
    if check_id == "GEN":
        return "Budget" if "credit" in note.lower() else "Provider block"
    if check_id in {"M11", "B16"}:  # the style prefix / locked text names a story element
        return "Story order"
    for name, ids in t.classes.items():
        if check_id in ids:
            return name
    return "Look and colour" if check_id.startswith(("G19", "F7")) else "Action"


def _match_class(t: Taxonomy, cls: str) -> str:
    return next((k for k in t.first if cls.lower().split()[0] in k.lower()), cls)


def choose(cls: str, attempt: int, skills_dir: Path, asset: str = "shot", source: str = "prompt") -> int:
    """First rung on the first failure, then the 'if it fails again' rung. Context words pick the clause."""
    t = taxonomy(str(skills_dir))
    key = _match_class(t, cls)
    text = t.first.get(key, "7") if attempt <= 1 else t.again.get(key, "7")
    if attempt >= 3 and (m := re.search(r"then\s+([1-7])", text)):
        return int(m.group(1))
    clauses = re.split(r"[;,]\s*", text)
    words = {"plate": ["plate"], "shot": ["else"], "locked": ["locked"], "prompt": ["prompt"], "reference": ["reference"]}
    for w in words.get(asset, []) + words.get(source, []):
        for c in clauses:
            if w in c.lower() and (n := re.search(r"\b([1-7])\b", c)):
                return int(n.group(1))
    n = re.search(r"\b([1-7])\b", text)
    return int(n.group(1)) if n else 7


def plan(failed: list[dict], attempt: int, skills_dir: Path, asset: str) -> dict:
    """One repair for a target: the cheapest rung across its failures (7 wins: the person decides)."""
    picks = []
    for v in failed:
        cls = classify(v["check_id"], skills_dir, v.get("note", ""))
        source = "locked" if "locked text" in v.get("note", "") or v["check_id"] == "M11" else "prompt"
        picks.append((choose(cls, attempt, skills_dir, asset, source), cls, v))
    rung, cls, v = max(picks, key=lambda p: (p[0] == 7, -p[0]))
    return {"rung": rung, "repair": RUNG_NAMES[rung], "class": cls, "because": v["check_id"], "note": v.get("note", "")}
