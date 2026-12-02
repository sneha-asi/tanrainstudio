"""Build the live radio cut and final mix from the film's approved timing and audio choices."""
from __future__ import annotations

import csv
import hashlib
import io
import math
import re
from pathlib import Path

from backend import media, sound
from backend.adapters.elevenlabs import ElevenLabs
from backend.checks.code_checks import code, cue_sheet
from backend.executors import Context, NeedsUser

DIALOGUE = {"dialogue", "voiceover"}
FIELDS = ["beat_id", "scene", "start_s", "end_s", "type", "character", "text", "audio_file", "notes"]


def timing(ctx: Context) -> list[dict]:
    rows = []
    seen = set()
    for line in ctx.store.read_text("line-timing.md").splitlines():
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if not re.fullmatch(r"\d+-\d+", cells[0]):
            continue
        if len(cells) not in {5, 6}:
            raise NeedsUser(f"Beat {cells[0]} needs a complete timing row.")
        beat, scene, kind = cells[:3]
        speaker, words, seconds = cells[3:] if len(cells) == 6 else ("", *cells[3:])
        try:
            seconds = float(seconds)
        except ValueError:
            seconds = 0
        if beat in seen or not scene.isdecimal() or not math.isfinite(seconds) or seconds <= 0:
            raise NeedsUser(f"Check the scene, ID and duration for beat {beat}.")
        seen.add(beat)
        rows.append(dict(beat_id=beat, scene=scene, type=kind.lower(), character=speaker,
                         text=words.replace(r"\|", "|"), seconds=seconds))
    if not rows:
        raise NeedsUser("The script needs beat timings before the radio cut can be built.")
    return rows


def provider(ctx: Context) -> ElevenLabs:
    if not ctx.settings.elevenlabs_api_key:
        raise NeedsUser("Add ELEVENLABS_API_KEY to the environment to generate audio.")
    return ElevenLabs(ctx.settings.elevenlabs_api_key.get_secret_value())


def line_text(row: dict) -> str:
    return (row.get("line") or row.get("text") or "").strip()


def spoken_lines(rows: list[dict]) -> list[dict]:
    return [row for row in rows if row.get("type", "").strip().lower() in DIALOGUE and line_text(row)]


def speaker_slug(row: dict) -> str:
    speaker = row.get("character") or "Narrator"
    slug = re.sub(r"[^\w-]+", "_", speaker.casefold()).strip("_")
    if not slug or not re.fullmatch(r"\d+-\d+", row["beat_id"]):
        raise NeedsUser("A spoken beat needs a valid ID and speaker.")
    return slug


def line_path(row: dict, final: bool) -> str:
    folder = "audio/final/voices" if final else "audio/scratch"
    return f"{folder}/{row['beat_id']}_{speaker_slug(row)}.mp3"


def locked_voice_prompt(ctx: Context, row: dict) -> str | None:
    rel = f"characters/{speaker_slug(row)}/acting-profile.md"
    if rel not in ctx.state.get("locks", {}) or not ctx.store.exists(rel):
        return None
    profile = ctx.store.read_text(rel)
    heading = re.search(r"(?im)^##\s+Voice prompt[^\n]*LOCKED[^\n]*\n", profile)
    if heading:
        section = re.split(r"(?m)^##\s+", profile[heading.end():], maxsplit=1)[0]
        match = re.search(r'(?ms)^EN:[ \t]*"(.+?)"[ \t]*(?:\n|$)', section)
        if match:
            return match.group(1)
    return None


async def voices(ctx: Context, final: bool = False) -> str:
    rows = cue_sheet(ctx) if final or ctx.store.exists("cue-sheet.csv") else timing(ctx)
    lines = spoken_lines(rows)
    voice_ids = {key.strip().casefold(): value for key, value in ctx.options.get("voice_ids", {}).items()}
    takes = []
    for row in lines:
        speaker = row.get("character") or "Narrator"
        voice_id = voice_ids.get(speaker.strip().casefold())
        if not voice_id:
            raise NeedsUser(f"Beat {row['beat_id']} needs an approved ElevenLabs voice ID for {speaker}.")
        prompt = locked_voice_prompt(ctx, row)
        if final and prompt is None:
            raise NeedsUser(f"{speaker} needs a locked voice prompt before recording final dialogue.")
        takes.append((row, voice_id, prompt))
    folder = "audio/final/voices" if final else "audio/scratch"
    manifest = f"{folder}/takes.json"
    saved = ctx.store.read_json(manifest, {})
    for row, voice_id, prompt in takes:
        rel = line_path(row, final)
        text = line_text(row)
        # ElevenLabs TTS takes a voice ID. The ID must be the voice approved
        # against this prompt. Keep the direction out of the spoken text.
        record = {"voice_id": voice_id, "voice_prompt": prompt, "text": text}
        if saved.get(rel) != record or not ctx.store.exists(rel):
            await provider(ctx).speech(voice_id, text, None, ctx.store.path(rel))
            saved[rel] = record
            ctx.store.write_json(manifest, saved)
    return f"{len(lines)} spoken lines"


@code("FS3")
def voice_slots(ctx: Context):
    if ctx.options.get("voice") == "wordless" or ctx.options.get("audio_source") == "seedance":
        return [("dialogue", None, "No ElevenLabs dialogue in this film", None)]
    verdicts = []
    for row in spoken_lines(cue_sheet(ctx)):
        rel = line_path(row, final=True)
        slot = float(row["end_s"]) - float(row["start_s"])
        if not ctx.store.exists(rel):
            verdicts.append((row["beat_id"], False, "Final recording is missing", None))
            continue
        seconds = media.audio_duration(ctx.store.path(rel))
        verdicts.append((row["beat_id"], slot > 0 and abs(seconds - slot) <= slot * 0.1,
                         f"{seconds:.3f}s in a {slot:.3f}s slot (±10%)", seconds))
    return verdicts or [("dialogue", None, "No spoken beats in the cue sheet", None)]


async def temp_sound(ctx: Context) -> str:
    if ctx.options.get("audio_source") == "seedance":
        return "Sound will be generated with the video."
    duration = sum(row["seconds"] for row in timing(ctx))
    request = sound.plan(ctx.options.get("music_mood"), duration)
    if request is None:
        return "No music direction selected."
    mood, length, rel = request
    if not ctx.store.exists(rel):
        await provider(ctx).music(mood, length, ctx.store.path(rel))
        ctx.store.append_jsonl("asset-log.jsonl", {"asset": rel, "source": "ElevenLabs Music",
                                                   "licence": "Verify release rights for the account plan."})
    ctx.store.write_json("audio/temp/plan.json", {"music": rel})
    return "Instrumental bed ready."


def radio_cut(ctx: Context) -> str:
    rows = timing(ctx)
    elapsed = 0.0
    tracks = []
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=FIELDS)
    writer.writeheader()
    for row in rows:
        seconds = row.pop("seconds")
        rel = ""
        if spoken_lines([row]) and ctx.options.get("voice") != "wordless" and ctx.options.get("audio_source") != "seedance":
            if not ctx.store.exists(rel := line_path(row, final=False)):
                raise NeedsUser(f"Beat {row['beat_id']} needs its scratch recording.")
            path = ctx.store.path(rel)
            seconds = max(seconds, media.audio_duration(path))
            tracks.append((path, elapsed, 1.0))
        end = round(elapsed + seconds, 3)
        writer.writerow(dict(row, start_s=f"{elapsed:.3f}", end_s=f"{end:.3f}", audio_file=rel, notes=""))
        elapsed = end
    total = elapsed + (2.5 if ctx.options.get("end_card", True) else 0)
    if total > ctx.options["length_s"]:
        raise NeedsUser(f"The cut with its end card is {total:.2f}s. Shorten it to fit {ctx.options['length_s']}s.")
    music = music_bed(ctx)
    if tracks or music:
        sound.mix(tracks, music, elapsed, ctx.store.path("radio-cut.wav"))
    ctx.store.write_text("cue-sheet.csv", output.getvalue())
    return f"{len(rows)} beats, {elapsed:.2f}s"


async def final_mix(ctx: Context) -> str:
    if ctx.options.get("audio_source") == "seedance":
        return "Using audio from the generated shots."
    rows = cue_sheet(ctx)
    if not rows:
        raise NeedsUser("Final sound needs the approved cue sheet.")
    duration = float(rows[-1]["end_s"])
    tracks: list[tuple[Path, float, float]] = []
    if ctx.options.get("voice") != "wordless":
        for row in spoken_lines(rows):
            rel = line_path(row, final=True)
            if not ctx.store.exists(rel):
                raise NeedsUser(f"The final recording for beat {row['beat_id']} is missing.")
            tracks.append((ctx.store.path(rel), float(row["start_s"]), 1.0))
    music = music_bed(ctx)
    mix = ctx.store.path("audio/final/mix.wav")
    if tracks or music:
        sound.mix(tracks, music, duration, mix)
        return "Mixed final audio"
    mix.unlink(missing_ok=True)
    return "No final audio selected"


def music_bed(ctx: Context) -> Path | None:
    track = ctx.store.read_json("audio/temp/plan.json", {}).get("music")
    if track and ctx.store.exists(track):
        return ctx.store.path(track)
    return None
