"""EventBus: one asyncio queue per subscriber, per film. Every event is also logged to events.jsonl."""
from __future__ import annotations

import asyncio
from collections import defaultdict

from backend.store import FilmStore, now


class EventBus:
    def __init__(self):
        self._subs: dict[str, set[asyncio.Queue]] = defaultdict(set)

    def subscribe(self, film: str) -> asyncio.Queue:
        q: asyncio.Queue = asyncio.Queue()
        self._subs[film].add(q)
        return q

    def unsubscribe(self, film: str, q: asyncio.Queue) -> None:
        self._subs[film].discard(q)

    def publish(self, store: FilmStore, kind: str, **data) -> dict:
        event = {"type": kind, "time": now(), **data}
        store.append_jsonl("events.jsonl", event)
        for q in list(self._subs[store.id]):
            q.put_nowait(event)
        return event


bus = EventBus()
