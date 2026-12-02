"""FastAPI app (docs/lld.md §11). REST + SSE over the orchestrator. Serves the built frontend if present."""
from __future__ import annotations

import asyncio
import json
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Body, Depends, FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

from backend.config import REPO, Settings, get_settings
from backend.orchestrator import Orchestrator
from backend.registry import BY_ID, STEPS
from backend import story, web


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    from backend.harness import Hooks
    orch = Orchestrator(settings, hooks=Hooks())

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        orch.resume_all()
        yield

    app = FastAPI(title="TanRain Studio", lifespan=lifespan)
    app.state.orch = orch
    app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_methods=["*"], allow_headers=["*"])

    def store_or_404(film_id: str):
        try:
            return orch.store(film_id)
        except KeyError:
            raise HTTPException(404, "no such film")

    @app.get("/api/health")
    def health(s: Settings = Depends(get_settings)) -> dict:
        return {"status": "ok", **s.public()}

    @app.get("/api/replay/films")
    def replay_films(s: Settings = Depends(get_settings)) -> list[str]:
        d = s.fixtures_dir
        return sorted(p.name for p in d.iterdir() if (p / "state.json").exists()) if d.exists() else []

    @app.get("/api/replay/films/{name}")
    def replay_film(name: str, s: Settings = Depends(get_settings)) -> dict:
        root = (s.fixtures_dir / name).resolve()
        if root.parent != s.fixtures_dir.resolve() or not (root / "state.json").exists():
            raise HTTPException(404, "no such recorded film")
        files = sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file())
        return {"name": name, "state": json.loads((root / "state.json").read_text()), "files": files}

    @app.get("/api/replay/films/{name}/form")
    def replay_form(name: str) -> dict:
        p = (settings.fixtures_dir / name / "brand" / "form.json").resolve()
        if settings.fixtures_dir.resolve() not in p.parents or not p.exists():
            raise HTTPException(404, "no sample form")
        form = json.loads(p.read_text())
        form.pop("_note", None)
        kit = form.get("brand", {}).get("kit")
        if isinstance(kit, str):
            root = p.parent.parent
            path = (root / kit).resolve()
            if root in path.parents and path.is_file():
                form["brand"]["kit"] = path.read_text()
        return form

    @app.get("/api/steps")
    def steps() -> list[dict]:
        return [{"id": s.id, "name": s.name, "plain": s.plain, "stage": s.stage, "approval": s.approval,
                 "kind": s.kind, "check": s.check} for s in STEPS]

    @app.get("/api/films")
    def films() -> list[dict]:
        out = []
        for f in orch.films():
            st = orch.store(f).state()
            out.append({"id": f, "idea": orch.store(f).read_json("form.json", {}).get("idea"), "current": orch.current(st)})
        return out

    @app.post("/api/films")
    def create_film(form: dict = Body(...)) -> dict:
        from backend.form import BrandForm
        from backend.guardrails import screen
        if (problems := screen(form)):
            raise HTTPException(422, " ".join(problems))
        try:
            BrandForm.model_validate(form)
        except Exception as e:
            raise HTTPException(422, str(e))
        return {"id": orch.create(form)}

    @app.get("/api/films/{film_id}")
    def film(film_id: str) -> dict:
        store = store_or_404(film_id)
        state = store.state()
        return {"id": film_id, "state": state, "current": orch.current(state), "files": store.files(),
                "form": store.read_json("form.json", {})}

    @app.post("/api/films/{film_id}/run")
    async def run(film_id: str) -> dict:
        store_or_404(film_id)
        return {"started": orch.start(film_id)}

    @app.post("/api/films/{film_id}/stops/{stop}/approve")
    async def approve(film_id: str, stop: str, body: dict = Body(default={})) -> dict:
        store_or_404(film_id)
        try:
            step = orch.approve(film_id, stop, body.get("choice"), body.get("note"))
        except (LookupError, ValueError) as e:
            raise HTTPException(409, str(e))
        orch.start(film_id)
        return {"approved": step.id}

    @app.post("/api/films/{film_id}/stops/{stop}/changes")
    async def changes(film_id: str, stop: str, body: dict = Body(...)) -> dict:
        store_or_404(film_id)
        try:
            step = orch.request_changes(film_id, stop, str(body.get("comment", "")))
        except LookupError as e:
            raise HTTPException(409, str(e))
        orch.start(film_id)
        return {"rerun": step.id}

    @app.get("/api/films/{film_id}/stops/{stop}")
    def stop_view(film_id: str, stop: str) -> dict:
        ctx = orch.context(store_or_404(film_id))
        builders = {"story": story.story_stop, **getattr(orch.hooks, "stops", {})}
        if stop not in builders:
            raise HTTPException(404, "no such stop")
        return {"stop": stop, "cost": ctx.state.get("cost", {}), **builders[stop](ctx)}

    @app.post("/api/brand/read")
    async def brand_read(body: dict = Body(...)) -> dict:
        url = str(body.get("url", ""))
        if not url.startswith(("http://", "https://")):
            raise HTTPException(422, "a website link starting with http(s)://")
        if settings.run_mode == "replay":
            raise HTTPException(409, "reading a website is a live-mode step; replay uses the sample brand kit")
        try:
            key = settings.firecrawl_api_key
            return await web.read_site(url, firecrawl_key=key.get_secret_value() if key else None)
        except Exception as e:
            raise HTTPException(502, f"couldn't read that site: {e}")

    @app.post("/api/films/{film_id}/shots/{beat}/leave-out")
    async def leave_out(film_id: str, beat: str) -> dict:
        """The brand's call when a shot can't be made: leave it out; its slot goes to the end card."""
        store = store_or_404(film_id)
        ctx = orch.context(store)
        st27 = ctx.state["steps"]["27"]
        sh = st27.get("shots", {}).get(beat)
        if not sh or sh["status"] != "needs_user":
            raise HTTPException(409, "that shot isn't waiting for you")
        sh["status"] = "dropped"
        st27["status"] = "waiting"
        ctx.save()
        store.append_jsonl("decision-log.jsonl", {"step": 27, "decision": f"leave out shot {beat}", "reason": sh.get("reason"),
                                                  "author": "person", "approved_by": "person", "timestamp": __import__("backend.store", fromlist=["now"]).now()})
        orch.start(film_id)
        return {"left_out": beat}

    @app.post("/api/films/{film_id}/changes/preview")
    def change_preview(film_id: str, change: dict = Body(...)) -> dict:
        from backend import changes
        try:
            return changes.affected(orch.context(store_or_404(film_id)), change)
        except (ValueError, KeyError) as e:
            raise HTTPException(422, str(e))

    @app.post("/api/films/{film_id}/changes/apply")
    async def change_apply(film_id: str, change: dict = Body(...)) -> dict:
        from backend import changes
        t = orch.tasks.get(film_id)
        if t and not t.done():
            raise HTTPException(409, "the film is still running; wait for it to stop")
        try:
            out = changes.apply(orch.context(store_or_404(film_id)), change)
        except (ValueError, KeyError) as e:
            raise HTTPException(422, str(e))
        orch.start(film_id)
        return out

    @app.get("/api/films/{film_id}/downloads")
    def downloads(film_id: str) -> list[dict]:
        st = store_or_404(film_id).state()
        return [{"name": e.split("/")[-1], "path": e, "label": e.split("_")[-1].replace(".mp4", "").replace("x", ":")}
                for e in st.get("exports", [])]

    @app.get("/api/films/{film_id}/events")
    async def events(film_id: str, request: Request):
        store = store_or_404(film_id)
        q = orch.bus.subscribe(film_id)

        async def stream():
            try:
                yield f"event: hello\ndata: {json.dumps({'film': film_id})}\n\n"
                while not await request.is_disconnected():
                    try:
                        e = await asyncio.wait_for(q.get(), timeout=15)
                        yield f"data: {json.dumps(e, ensure_ascii=False)}\n\n"
                    except asyncio.TimeoutError:
                        yield ": keep-alive\n\n"
            finally:
                orch.bus.unsubscribe(film_id, q)
        return StreamingResponse(stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})

    @app.get("/api/films/{film_id}/log/{name}")
    def log(film_id: str, name: str) -> list[dict]:
        if name not in {"events", "verdicts", "repairs", "decisions", "credits", "jobs"}:
            raise HTTPException(404, "no such log")
        rel = {"verdicts": "checks/verdicts.jsonl", "repairs": "checks/repairs.jsonl",
               "decisions": "decision-log.jsonl"}.get(name, f"{name}.jsonl")
        return store_or_404(film_id).read_jsonl(rel)

    @app.get("/api/films/{film_id}/files/{path:path}")
    def file(film_id: str, path: str):
        store = store_or_404(film_id)
        try:
            p = store.path(path)
        except ValueError:
            raise HTTPException(404, "no such file")
        if not p.is_file() or p.name in {"state.json"}:
            raise HTTPException(404, "no such file")
        return FileResponse(p)

    dist = REPO / "frontend" / "dist"
    if dist.exists():
        app.mount("/assets", StaticFiles(directory=dist / "assets"), name="assets")

        @app.get("/{rest:path}")
        def spa(rest: str):
            if rest.startswith("api") or "." in rest.rsplit("/", 1)[-1]:
                raise HTTPException(404, "not found")
            return FileResponse(dist / "index.html")

    return app


app = create_app()
