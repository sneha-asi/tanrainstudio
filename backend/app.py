"""FastAPI app. M0: health and read-only access to the replay fixtures."""
import json

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.config import Settings, get_settings

app = FastAPI(title="TanRain Studio")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])


@app.get("/api/health")
def health(settings: Settings = Depends(get_settings)) -> dict:
    return {"status": "ok", **settings.public()}


@app.get("/api/replay/films")
def replay_films(settings: Settings = Depends(get_settings)) -> list[str]:
    d = settings.fixtures_dir
    return sorted(p.name for p in d.iterdir() if (p / "state.json").exists()) if d.exists() else []


@app.get("/api/replay/films/{name}")
def replay_film(name: str, settings: Settings = Depends(get_settings)) -> dict:
    root = (settings.fixtures_dir / name).resolve()
    if root.parent != settings.fixtures_dir.resolve() or not (root / "state.json").exists():
        raise HTTPException(404, "no such recorded film")
    files = sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file())
    return {"name": name, "state": json.loads((root / "state.json").read_text()), "files": files}
