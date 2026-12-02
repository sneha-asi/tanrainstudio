"""The film's sound from the locked cue sheet (skills/sound-designer/references/elevenlabs-sound.md).

plan(): ambience/effects per beat and music-bed sections, built only from the cue-sheet notes and
the brief's music mood (nothing invented). generate(): ElevenLabs sound-generation (free tier) for
each item. mix(): places everything against the actual cut times (J-cuts, crossfades, loudness).
"""
from __future__ import annotations

import re
from pathlib import Path

from backend import media

MUSIC = re.compile(r"\bmusic\b", re.I)
REST = re.compile(r"drops? out|stops|silence|no music", re.I)
J_CUT = 0.3


def plan(cues: list[dict], music_mood: str | None) -> dict:
    sfx, sections, playing, cur = [], [], False, None
    for r in cues:
        clauses = [c.strip() for c in re.split(r";", r.get("notes", "")) if c.strip()]
        music = [c for c in clauses if MUSIC.search(c)]
        sounds = [re.sub(r"^ambience:\s*", "", c) for c in clauses if not MUSIC.search(c)]
        start, end = float(r["start_s"]), float(r["end_s"])
        if sounds:
            sfx.append({"beat": r["beat_id"], "start": start, "dur": round(end - start, 2),
                        "prompt": ", ".join(sounds), "file": f"sfx_{r['beat_id']}.mp3"})
        if music:
            playing = not REST.search(" ".join(music))
        if playing:
            if cur and abs(cur["end"] - start) < 0.01:
                cur["end"], cur["cues"] = end, cur["cues"] + music
            else:
                cur = {"start": start, "end": end, "cues": list(music)}
                sections.append(cur)
        else:
            cur = None
    if music_mood and cues and not sections and not any(MUSIC.search(r.get("notes", "")) for r in cues):
        sections.append({"start": float(cues[0]["start_s"]), "end": float(cues[-1]["end_s"]), "cues": []})
    mood = music_mood or "gentle"
    for i, s in enumerate(sections):
        cues_txt = ", then ".join(re.sub(r"^music\s*", "", c, flags=re.I) for c in s["cues"]) or "steady"
        s.update(dur=round(min(22.0, s["end"] - s["start"]), 2), file=f"music_{i + 1}.mp3",
                 prompt=f"Instrumental music, no vocals, {mood}; {cues_txt}")
    return {"sfx": sfx, "music": sections}


async def generate(p: dict, dest: Path, el) -> list[dict]:
    """One ElevenLabs sound-generation call per item. Returns asset-log records."""
    dest.mkdir(parents=True, exist_ok=True)
    log = []
    for item in p["sfx"] + p["music"]:
        path = dest / item["file"]
        if path.exists():
            continue
        await el.sound(item["prompt"], max(0.5, min(22.0, item["dur"] + J_CUT)), path)
        log.append({"asset": item["file"], "source": "ElevenLabs sound-generation", "prompt": item["prompt"],
                    "licence": "free plan: non-commercial use with attribution; a paid plan is needed for a brand release"})
    return log


def mix(p: dict, audio_dir: Path, cut_times: dict[str, float], total: float, out: Path,
        voices: list[tuple[Path, float, float]] | None = None) -> Path:
    """Places each beat's sound at its real cut time (J-cut for ambience), music sections cross-faded."""
    inputs, filters, labels = [], [], []
    for item in p["sfx"]:
        f = audio_dir / item["file"]
        if not f.exists():
            continue
        t = max(0.0, cut_times.get(item["beat"], item["start"]) - (J_CUT if item["start"] > 0 else 0))
        i = len(inputs) // 2
        inputs += ["-i", str(f)]
        filters.append(f"[{i}:a]afade=t=in:d=0.2,afade=t=out:st={max(0.1, item['dur'] + J_CUT - 0.4):.2f}:d=0.4,"
                       f"adelay={int(t * 1000)}:all=1[s{i}]")
        labels.append(f"[s{i}]")
    first_beat = {round(it["start"], 2): it["beat"] for it in p["sfx"]}
    music_labels = []
    for k, sec in enumerate(p["music"]):
        f = audio_dir / sec["file"]
        if not f.exists():
            continue
        start = cut_times.get(first_beat.get(round(sec["start"], 2), ""), sec["start"])
        i = len(inputs) // 2
        inputs += ["-i", str(f)]
        fade_out_st = max(0.1, sec["dur"] - (2.0 if k == len(p["music"]) - 1 else 0.5))
        filters.append(f"[{i}:a]volume=0.4,afade=t=in:d=0.5,afade=t=out:st={fade_out_st:.2f}:d={min(2.0, sec['dur']):.2f},"
                       f"adelay={int(start * 1000)}:all=1[m{i}]")
        music_labels.append(f"[m{i}]")

    if voices:
        out.parent.mkdir(parents=True, exist_ok=True)
        voice_path = out.with_suffix(".dialogue.wav")
        media.mix_audio(voices, total, voice_path)
        i = len(inputs) // 2
        inputs += ["-i", str(voice_path)]
        if music_labels:
            filters += [
                f"[{i}:a]asplit[dialogue][detector]",
                f"{''.join(music_labels)}amix=inputs={len(music_labels)}:normalize=0,apad=whole_dur={total:.3f}[bed]",
                "[bed][detector]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300:level_sc=4[ducked]",
            ]
            labels.extend(["[dialogue]", "[ducked]"])
        else:
            labels.append(f"[{i}:a]")
    else:
        labels.extend(music_labels)
    if not labels:
        raise FileNotFoundError("no sound files to mix")
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,apad=whole_dur={total:.3f},atrim=0:{total:.3f},"
                   "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        media.ff(*inputs, "-filter_complex", ";".join(filters), "-map", "[out]", "-ac", "2", "-c:a", "pcm_s24le", str(out))
    finally:
        if voices:
            voice_path.unlink(missing_ok=True)
    return out
