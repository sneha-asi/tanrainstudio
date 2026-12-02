"""Makes the replay film's sound once with ElevenLabs (free-tier sound-generation) and saves it to the fixtures.

    ELEVENLABS_API_KEY=... python -m scripts.make_replay_sound   (in the cloud env the proxy adds the key)
"""
import asyncio
import csv
import json
import os

from backend import sound
from backend.adapters.elevenlabs import ElevenLabs
from backend.config import REPO

FX = REPO / "fixtures" / "replay" / "stargazing"


async def main():
    cues = list(csv.DictReader(open(FX / "cue-sheet.csv")))
    form = json.loads((FX / "brand" / "form.json").read_text())
    p = sound.plan(cues, form["options"].get("music_mood"))
    el = ElevenLabs(os.environ.get("ELEVENLABS_API_KEY", "proxy-injected"))
    log = await sound.generate(p, FX / "audio", el)
    (FX / "audio" / "plan.json").write_text(json.dumps(p, indent=1))
    (FX / "audio" / "asset-log.jsonl").write_text("".join(json.dumps(r) + "\n" for r in log))
    print(f"{len(log)} sounds made")

asyncio.run(main())
