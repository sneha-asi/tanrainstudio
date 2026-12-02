"""Capture the backend's Stargazing checkpoints for the standalone Vercel demo."""
from __future__ import annotations

import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient

from backend import media
from backend.app import create_app
from backend.config import REPO, Settings
from backend.tests.conftest import wait_for

STOPS = [(3, "story", "Brave in the Dark"), (9, "story", None), (12, "moodboard", "fix"),
         (13, "storyboard", None), (26, "cost", None)]


def export() -> None:
    output = REPO / "frontend/src/assets/browser-replay"
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="tanrain-browser-replay-") as tmp:
        settings = Settings(run_mode="replay", films_dir=Path(tmp), replay_delay=0)
        with TestClient(create_app(settings)) as app:
            def get(path: str):
                response = app.get("/api" + path)
                response.raise_for_status()
                return response.json()

            form = get("/replay/films/stargazing/form")
            film_id = app.post("/api/films", json=form).json()["id"]
            route = f"/films/{film_id}"
            app.post("/api" + route + "/run").raise_for_status()
            checkpoints = []
            for step, stop, choice in STOPS:
                film = wait_for(app, film_id, lambda f: f["current"] == {
                    "step": step, "stop": stop, "status": "needs_approval",
                }, 90)
                checkpoints.append({"film": film, "review": get(f"{route}/stops/{stop}"),
                                    "events": get(f"{route}/log/events")})
                app.post(f"/api{route}/stops/{stop}/approve", json={"choice": choice}).raise_for_status()
            film = wait_for(app, film_id, lambda f: f["current"] is None, 120)
            checkpoints.append({"film": film, "review": None, "events": get(f"{route}/log/events")})
            for rel in {img for stage in checkpoints for img in artwork(stage["review"])}:
                shutil.copyfile(settings.films_dir / film_id / rel, output / rel.replace("/", "_"))
            for ratio, target in (
                ("16x9", output.parent / "stargazing-film.mp4"),
                ("9x16", output / "stargazing-portrait.mp4"),
            ):
                source = settings.films_dir / film_id / "final" / f"film_{ratio}.mp4"
                media.ff("-i", str(source), "-c:v", "libx264", "-crf", "24",
                         "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(target))
            data = {"form": form, "steps": get("/steps"), "checkpoints": checkpoints}
            (output / "checkpoints.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")


def artwork(review: dict | None) -> list[str]:
    if review is None:
        return []
    return list(review.get("boards", [])) + [frame["image"] for frame in review.get("frames", [])]


if __name__ == "__main__":
    export()
