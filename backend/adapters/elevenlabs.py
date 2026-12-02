"""ElevenLabs adapter: voices (text-to-speech) and music. Key sent only in the xi-api-key header."""
from __future__ import annotations

from pathlib import Path
import re

import httpx

BASE = "https://api.elevenlabs.io"


class ElevenLabs:
    def __init__(self, key: str, transport: httpx.AsyncBaseTransport | None = None):
        self.headers = {"xi-api-key": key}
        self.transport = transport

    async def _bytes(self, path: str, body: dict) -> bytes:
        async with httpx.AsyncClient(base_url=BASE, headers=self.headers, timeout=300, transport=self.transport) as c:
            r = await c.post(path, json=body, params={"output_format": "mp3_44100_128"})
            if r.status_code >= 400:
                raise RuntimeError(f"ElevenLabs {r.status_code}: {r.text[:200]}")
            return r.content

    async def speech(self, voice_id: str, text: str, voice_settings: dict | None, dest: Path) -> Path:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", voice_id):
            raise ValueError("Invalid ElevenLabs voice ID.")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(await self._bytes(f"/v1/text-to-speech/{voice_id}", {"text": text, "voice_settings": voice_settings or {}}))
        return dest

    async def sound(self, text: str, duration_s: float, dest: Path, prompt_influence: float = 0.5) -> Path:
        """Ambience, effects or a music bed (works on the free plan)."""
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(await self._bytes("/v1/sound-generation", {"text": text, "duration_seconds": round(duration_s, 2),
                                                                     "prompt_influence": prompt_influence}))
        return dest

    async def music(self, prompt: str, length_ms: int, dest: Path) -> Path:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(await self._bytes("/v1/music", {"prompt": prompt, "music_length_ms": length_ms, "force_instrumental": True}))
        return dest
