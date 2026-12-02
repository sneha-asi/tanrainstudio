"""Plan a music bed from the film brief and mix it under timed dialogue."""
from __future__ import annotations

import hashlib
from pathlib import Path

from backend import media


def plan(mood: str | None, duration: float) -> tuple[str, int, str] | None:
    if not mood or not mood.strip():
        return None
    length = max(3000, round(duration * 1000))
    digest = hashlib.sha256(f"{mood}\0{length}".encode()).hexdigest()[:16]
    return mood, length, f"audio/temp/music-{digest}.mp3"


def mix(tracks: list[tuple[Path, float, float]], music: Path | None, duration: float, out: Path) -> None:
    if music is None:
        media.mix_audio(tracks, duration, out)
        return
    if not tracks:
        media.mix_audio([(music, 0.0, 1.0)], duration, out)
        return

    voice = out.with_name(out.stem + ".dialogue.wav")
    media.mix_audio(tracks, duration, voice)
    scratch = out.with_suffix(".partial.wav")
    try:
        media.ff(
            "-i", str(voice), "-i", str(music), "-filter_complex",
            "[0:a]asplit[dialogue][detector];"
            "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.45,apad[bed];"
            "[bed][detector]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300:level_sc=4[ducked];"
            "[dialogue][ducked]amix=inputs=2:normalize=0:duration=first,"
            "alimiter=limit=0.95:level=0[mix]",
            "-map", "[mix]", "-t", f"{duration:.3f}", "-c:a", "pcm_s24le", str(scratch),
        )
        scratch.replace(out)
    finally:
        voice.unlink(missing_ok=True)
        scratch.unlink(missing_ok=True)
