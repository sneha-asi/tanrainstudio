"""Film folder I/O (docs/lld.md §6): atomic writes, state.json, append-only JSONL, locks."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path

_lock = threading.Lock()


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    if path.is_dir():
        for p in sorted(x for x in path.rglob("*") if x.is_file()):
            h.update(str(p.relative_to(path)).encode())
            h.update(p.read_bytes())
    else:
        h.update(path.read_bytes())
    return "sha256:" + h.hexdigest()


class FilmStore:
    """One film = one folder. Everything the harness knows is in here, so a restart resumes."""

    def __init__(self, root: Path):
        self.root = Path(root)

    @property
    def id(self) -> str:
        return self.root.name

    def path(self, rel: str) -> Path:
        p = (self.root / rel).resolve()
        if self.root.resolve() not in p.parents and p != self.root.resolve():
            raise ValueError(f"path escapes the film folder: {rel}")
        return p

    def exists(self, rel: str) -> bool:
        return self.path(rel).exists()

    def read_text(self, rel: str) -> str:
        return self.path(rel).read_text()

    def read_json(self, rel: str, default=None):
        p = self.path(rel)
        return json.loads(p.read_text()) if p.exists() else default

    def write_text(self, rel: str, text: str) -> None:
        self.write_bytes(rel, text.encode())

    def write_bytes(self, rel: str, data: bytes) -> None:
        p = self.path(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=".tmp-")
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, p)

    def write_json(self, rel: str, obj) -> None:
        self.write_text(rel, json.dumps(obj, indent=1, ensure_ascii=False))

    def append_jsonl(self, rel: str, record: dict) -> None:
        p = self.path(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        with _lock, open(p, "a") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    def read_jsonl(self, rel: str) -> list[dict]:
        p = self.path(rel)
        return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []

    # state.json -------------------------------------------------------------
    def state(self) -> dict:
        return self.read_json("state.json", {})

    def save_state(self, state: dict) -> None:
        with _lock:
            self.write_json("state.json", state)

    def files(self) -> list[str]:
        return sorted(str(p.relative_to(self.root)) for p in self.root.rglob("*")
                      if p.is_file() and not p.name.startswith(".tmp-"))

    # locks ------------------------------------------------------------------
    def lock(self, state: dict, rels: list[str]) -> None:
        """Records the hash of every file written so far; a folder locks file by file."""
        for rel in rels:
            p = self.path(rel)
            if p.is_dir():
                self.lock(state, [str(f.relative_to(self.root)) for f in sorted(p.rglob("*")) if f.is_file()])
            elif p.exists():
                state.setdefault("locks", {})[rel] = sha256(p)

    def changed_locks(self, state: dict) -> list[str]:
        """Locked artifacts whose bytes no longer match their recorded hash."""
        return [rel for rel, h in state.get("locks", {}).items()
                if not self.exists(rel) or sha256(self.path(rel)) != h]
