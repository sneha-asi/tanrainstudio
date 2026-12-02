"""Replay adapter: serves the recorded test run (fixtures/replay/<film>/). No network, no credits."""
from __future__ import annotations

import asyncio
import shutil
from pathlib import Path

from backend.store import FilmStore


class FakeAdapter:
    def __init__(self, fixture_root: Path, delay: float = 0.0):
        self.root = Path(fixture_root)
        self.delay = delay

    def path(self, rel: str) -> Path:
        return self.root / rel

    def has(self, rel: str) -> bool:
        return self.path(rel).exists()

    async def wait(self, factor: float = 1.0) -> None:
        if self.delay:
            await asyncio.sleep(self.delay * factor)

    async def copy(self, store: FilmStore, mapping: dict[str, str]) -> list[str]:
        """Copy recorded files into the film folder: {film path: fixture path}."""
        await self.wait()
        written = []
        for dest, src in mapping.items():
            s = self.path(src)
            if not s.exists():
                raise FileNotFoundError(f"recorded run has no {src}")
            d = store.path(dest)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(s, d)
            written.append(dest)
        return written
