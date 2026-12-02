"""Executors: what each step does. Generic by kind; a few steps add their own work.

In replay mode the adapters serve the recorded run; in live mode they call real providers.
Step-specific code is registered with @step_executor and receives the same Context.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Awaitable, Callable

from backend.adapters.fake import FakeAdapter
from backend.config import Settings
from backend.registry import Step
from backend.store import FilmStore


class NeedsUser(Exception):
    """Stop the step and hand it to the person, with a plain-language reason."""


@dataclass
class Context:
    store: FilmStore
    state: dict
    settings: Settings
    fake: FakeAdapter | None
    publish: Callable[..., dict]
    extra: dict = field(default_factory=dict)

    @property
    def options(self) -> dict:
        return self.state.get("options", {})

    @property
    def replay(self) -> bool:
        return self.settings.run_mode == "replay"

    def save(self) -> None:
        self.store.save_state(self.state)


Executor = Callable[[Step, Context], Awaitable[str | None]]
SPECIAL: dict[int, Executor] = {}


def step_executor(step_id: int):
    def deco(fn: Executor) -> Executor:
        SPECIAL[step_id] = fn
        return fn
    return deco


async def run_step(step: Step, ctx: Context) -> str | None:
    """Runs one step; returns an optional note for the step list."""
    if step.id in SPECIAL:
        return await SPECIAL[step.id](step, ctx)
    if ctx.replay:
        if step.replay:
            await ctx.fake.copy(ctx.store, step.replay)
            return None
        await ctx.fake.wait(0.5)
        return "in the recorded run this was done inside the next step"
    return await live_step(step, ctx)


async def live_step(step: Step, ctx: Context) -> str | None:
    from backend import live  # imported lazily: replay never needs provider SDKs
    return await live.run(step, ctx)
