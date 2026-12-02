"""Assemble the Stargazing payoff repair and optionally request a free estimate."""
from __future__ import annotations

import argparse
import asyncio
import os

from backend import assembler
from backend.adapters.higgsfield import Higgsfield
from backend.config import Settings
from backend.executors import Context
from backend.store import FilmStore

BEAT = "05-01"


def repair(settings: Settings, references: list[str]) -> tuple[str, dict]:
    store = FilmStore(settings.fixtures_dir / "stargazing")
    form = store.read_json("brand/form.json")
    ctx = Context(store, {"options": form["options"]}, settings, None, lambda *a, **k: {})
    recorded = next(shot for shot in store.read_json("shotlist/shots.json") if shot["beat"] == BEAT)
    action, camera, _ = recorded["action"].partition("Camera:")
    if not camera:
        raise ValueError("Recorded shot is missing its camera direction.")
    revised = {
        **recorded,
        "action": (
            "Reference 1 anchors Asha's silhouette, reference 2 her face, reference 3 Noor's identity, "
            "and reference 4 the hilltop. "
            + action
            + "Camera: low side-on view at blanket height. Keep Asha on screen left and Noor on screen right, "
            "with both hands on the blanket in the near foreground and a narrow band of sky behind them. "
            "Hold the camera steady as Asha reaches. End with their linked hands resting on the blanket and both faces turned toward the sky."
        ),
    }
    body = {
        **recorded["body"], "prompt": assembler.assemble(revised, ctx), "duration": 6, "resolution": "720p",
        "aspect_ratio": "16:9", "generate_audio": False,
    }
    if references:
        if len(references) != len(recorded["refs"]):
            raise ValueError("Supply four cleared reference URLs in the recorded order.")
        body["image_urls"] = references
    return recorded["model"], body


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--estimate", action="store_true")
    parser.add_argument("--reference", action="append", default=[], help="Cleared public URL, in recorded order")
    args = parser.parse_args()
    model, body = repair(Settings(), args.reference)
    if not args.estimate:
        print(body["prompt"])
        return
    key = os.getenv("HIGGSFIELD_API_KEY")
    if not key:
        raise SystemExit("Free estimate pending: HIGGSFIELD_API_KEY is absent from the process environment.")
    if not args.reference:
        raise SystemExit("Confirm clearance by supplying the four public reference URLs before estimating.")
    price = asyncio.run(Higgsfield(key).estimate(model, body))
    print(f"Estimated cost for one 6s 720p repair: USD {price:.4f}")


if __name__ == "__main__":
    main()
