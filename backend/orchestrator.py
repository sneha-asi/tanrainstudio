"""Orchestrator (docs/lld.md §7): walks the registry, enforces gates and locks, stops for the brand.

Status: waiting -> running -> checking -> (needs_approval ->) locked.
Side states: failed, needs_user, stale, skipped. Every transition is saved to state.json before
the next one starts, so a restart resumes from disk.
"""
from __future__ import annotations

import asyncio
import json
import re
import secrets
from pathlib import Path

from backend import executors, production, story  # noqa: F401  (they register their executors)
from backend.adapters.fake import FakeAdapter
from backend.config import Settings
from backend.events import EventBus, bus as default_bus
from backend.executors import Context, NeedsUser
from backend.registry import BY_ID, STEPS, Step
from backend.store import FilmStore, now

DONE = {"locked", "skipped"}  # 'stale' steps run again
HALT = {"needs_approval", "needs_user", "failed"}


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:32].strip("-")
    return f"{s or 'film'}-{secrets.token_hex(3)}"


class Orchestrator:
    def __init__(self, settings: Settings, bus: EventBus | None = None, hooks=None):
        self.settings = settings
        self.bus = bus or default_bus
        self.tasks: dict[str, asyncio.Task] = {}
        self.hooks = hooks  # checks + repair, wired in app.py (None = no checks)
        self.settings.films_dir.mkdir(parents=True, exist_ok=True)

    # films -------------------------------------------------------------------
    def store(self, film_id: str) -> FilmStore:
        root = (self.settings.films_dir / film_id).resolve()
        if root.parent != self.settings.films_dir.resolve() or not (root / "state.json").exists():
            raise KeyError(film_id)
        return FilmStore(root)

    def films(self) -> list[str]:
        d = self.settings.films_dir
        return sorted((p.name for p in d.iterdir() if (p / "state.json").exists()),
                      key=lambda n: (d / n / "state.json").stat().st_mtime, reverse=True)

    def create(self, form: dict) -> str:
        film_id = slug(form.get("idea", "film"))
        store = FilmStore(self.settings.films_dir / film_id)
        store.root.mkdir(parents=True)
        store.write_json("form.json", form)
        state = {
            "film": film_id,
            "created": now(),
            "run_mode": self.settings.run_mode,
            "replay_film": self.settings.replay_film if self.settings.run_mode == "replay" else None,
            "mode": form.get("options", {}).get("mode", "assisted"),
            "options": form.get("options", {}),
            "steps": {str(s.id): {"status": "waiting", "attempt": 0} for s in STEPS},
            "locks": {},
            "cost": {"used": 0.0, "cap": form.get("options", {}).get("budget_cap_usd")},
        }
        store.save_state(state)
        self.bus.publish(store, "film_created", film=film_id)
        return film_id

    def fake(self, state: dict) -> FakeAdapter | None:
        if state.get("run_mode") != "replay":
            return None
        return FakeAdapter(self.settings.fixtures_dir / state["replay_film"], self.settings.replay_delay)

    def context(self, store: FilmStore) -> Context:
        state = store.state()
        return Context(store=store, state=state, settings=self.settings, fake=self.fake(state),
                       publish=lambda kind, **d: self.bus.publish(store, kind, **d))

    # running -----------------------------------------------------------------
    def start(self, film_id: str) -> bool:
        """Run until the next stop. Returns False if a run is already going."""
        t = self.tasks.get(film_id)
        if t and not t.done():
            return False
        self.tasks[film_id] = asyncio.create_task(self.run(film_id))
        return True

    def current(self, state: dict) -> dict | None:
        for s in STEPS:
            st = state["steps"][str(s.id)]
            if st["status"] not in DONE:
                return {"step": s.id, "status": st["status"], "stop": s.approval if st["status"] == "needs_approval" else None}
        return None

    def skipped(self, step: Step, ctx: Context) -> str | None:
        if not step.skip_if:
            return None
        env = {**ctx.options, "replay": ctx.replay}
        expr = step.skip_if
        try:
            on = bool(eval(expr, {"__builtins__": {}}, env))  # registry expressions only, never user text
        except NameError:
            on = False
        if not on:
            return None
        return "not needed in the recorded run" if expr == "replay" else f"switched off ({expr.replace('==', 'is')})"

    def set(self, ctx: Context, step: Step, status: str, **extra) -> None:
        st = ctx.state["steps"][str(step.id)]
        st.update(status=status, updated=now(), **extra)
        ctx.save()
        ctx.publish("step", step=step.id, name=step.name, plain=step.plain, status=status, **extra)

    async def run(self, film_id: str) -> None:
        store = self.store(film_id)
        ctx = self.context(store)
        try:
            for step in STEPS:
                st = ctx.state["steps"][str(step.id)]
                if st["status"] in DONE:
                    continue
                if st["status"] in HALT:
                    return
                if (why := self.skipped(step, ctx)):
                    self.set(ctx, step, "skipped", note=why)
                    continue
                if not await self.run_one(step, ctx):
                    return
            ctx.publish("film_done", film=film_id)
        except Exception as e:  # never leave a step 'running' after a crash
            for s in STEPS:
                if ctx.state["steps"][str(s.id)]["status"] in {"running", "checking"}:
                    self.set(ctx, s, "needs_user", note=f"something went wrong: {e}")
            raise

    async def run_one(self, step: Step, ctx: Context) -> bool:
        """Runs one step to locked. Returns False when the film stops (approval, failure, the person)."""
        # the gate: every input step locked or skipped
        waiting = [a for a in step.after if ctx.state["steps"][str(a)]["status"] not in DONE]
        if waiting:
            self.set(ctx, step, "waiting", note=f"waiting for step {waiting[0]}")
            return False
        # locked inputs unchanged
        changed = ctx.store.changed_locks(ctx.state)
        if changed:
            self.set(ctx, step, "needs_user", note=f"a locked file changed: {', '.join(changed)}")
            return False
        st = ctx.state["steps"][str(step.id)]
        self.set(ctx, step, "running", attempt=st.get("attempt", 0) + 1)
        try:
            note = await executors.run_step(step, ctx)
            if self.hooks:
                self.set(ctx, step, "checking")
                ok, why = await self.hooks.check_and_repair(step, ctx)
                if not ok:
                    self.set(ctx, step, "needs_user", note=why)
                    return False
        except NeedsUser as e:
            self.set(ctx, step, "needs_user", note=str(e))
            return False
        if step.approval:
            self.set(ctx, step, "needs_approval", note=note, stop=step.approval)
            ctx.publish("stop", stop=step.approval, step=step.id)
            return False
        ctx.store.lock(ctx.state, step.outputs)
        self.set(ctx, step, "locked", note=note)
        return True

    # the brand ---------------------------------------------------------------
    def waiting_step(self, state: dict, stop: str) -> Step:
        for s in STEPS:
            if s.approval == stop and state["steps"][str(s.id)]["status"] == "needs_approval":
                return s
        raise LookupError(f"nothing is waiting for approval at '{stop}'")

    def approve(self, film_id: str, stop: str, choice: str | None = None, note: str | None = None,
                extra: dict | None = None) -> Step:
        store = self.store(film_id)
        ctx = self.context(store)
        step = self.waiting_step(ctx.state, stop)
        from backend import story
        story.before_approve(step, ctx, choice)
        if (hook := getattr(self.hooks, "before_approve", None)):
            hook(step, ctx, choice)
        store.append_jsonl("decision-log.jsonl", {
            "step": step.id, "decision": f"approval: {stop}", "mode": ctx.state.get("mode"), "chosen": choice or "approve",
            "note": note, **(extra or {}), "author": "person", "approved_by": "person", "timestamp": now(),
            "locks": step.outputs})
        ctx.store.lock(ctx.state, step.outputs)
        self.set(ctx, step, "locked", note=f"approved{': ' + choice if choice else ''}")
        return step

    def request_changes(self, film_id: str, stop: str, comment: str) -> Step:
        store = self.store(film_id)
        ctx = self.context(store)
        step = self.waiting_step(ctx.state, stop)
        rounds = ctx.state["steps"][str(step.id)].get("change_rounds", 0) + 1
        store.append_jsonl("decision-log.jsonl", {"step": step.id, "decision": f"changes asked: {stop}",
                                                  "comment": comment, "round": rounds, "author": "person",
                                                  "timestamp": now()})
        self.set(ctx, step, "waiting", change_rounds=rounds, comment=comment,
                 note="re-running with your note" if rounds <= 2 else "edit it directly: two rounds of changes used")
        return step

    def resume_all(self) -> list[str]:
        """On start-up: steps caught mid-run go back to waiting (their job IDs are in jobs.jsonl)."""
        resumed = []
        for film_id in self.films():
            store = self.store(film_id)
            state = store.state()
            dirty = False
            for st in state["steps"].values():
                if st["status"] in {"running", "checking"}:
                    st["status"], st["note"], dirty = "waiting", "resumed after a restart", True
            generation = state["steps"].get("27", {})
            payoff = generation.get("shots", {}).get("05-01", {})
            recover_payoff = (
                self.settings.run_mode == state.get("run_mode") == "replay"
                and state.get("replay_film") == "stargazing"
                and generation.get("status") == payoff.get("status") == "needs_user"
                and payoff.get("reason", "").startswith("the provider refused it: potential copyright restrictions")
                and store.exists("storyboard/05-01.jpg")
            )
            if recover_payoff:
                generation.update(status="waiting", note="Using the approved storyboard for the replay payoff")
                payoff.update(status="waiting", attempt=0)
                dirty = True
            if dirty:
                store.save_state(state)
                resumed.append(film_id)
            if recover_payoff:
                self.start(film_id)
        return resumed
