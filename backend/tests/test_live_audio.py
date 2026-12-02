import json

import httpx
import pytest

from backend import live_audio, media
from backend.adapters.elevenlabs import ElevenLabs
from backend.checks.code_checks import cue_sheet
from backend.executors import Context, NeedsUser, live_step
from backend.registry import BY_ID
from backend.store import FilmStore


@pytest.mark.asyncio
async def test_live_dialogue_and_music_mix(settings, tmp_path, monkeypatch):
    fixture = tmp_path / "provider.mp3"
    media.ff("-f", "lavfi", "-i", "sine=frequency=440:duration=1.94", str(fixture))
    requested = []

    def request(req):
        requested.append((req.url.path, json.loads(req.content)))
        return httpx.Response(200, content=fixture.read_bytes())

    mock = ElevenLabs("mock", transport=httpx.MockTransport(request))
    monkeypatch.setattr(live_audio, "provider", lambda ctx: mock)
    store = FilmStore(tmp_path / "film")
    opts = {"length_s": 6, "voice": "characters speak", "voice_ids": {"Speaker": "voice1"},
            "music_mood": "Approved music direction"}
    ctx = Context(store, {"options": opts}, settings, None, lambda *a, **k: {})
    store.write_text("line-timing.md",
                     "| 01-01 | 1 | action | | Approved action | 1 |\n"
                     "| 01-02 | 1 | dialogue | Speaker | Approved line | 2 |\n")
    await live_step(BY_ID[7], ctx)
    await live_step(BY_ID[7], ctx)  # a resumed stage reuses existing provider files
    await live_step(BY_ID[8], ctx)
    await live_step(BY_ID[9], ctx)
    store.write_text("cue-sheet.csv", store.read_text("cue-sheet.csv").replace(",text,", ",line,", 1))
    profile = "characters/speaker/acting-profile.md"
    store.write_text(profile, '# Speaker\n\n## Voice prompt — LOCKED, paste verbatim\nEN: "A calm, soft-spoken voice."\n')
    store.lock(ctx.state, [profile])
    await live_step(BY_ID[28], ctx)
    assert store.exists("audio/final/voices/01-02_speaker.mp3")
    assert store.read_json("audio/final/voices/takes.json", {})["audio/final/voices/01-02_speaker.mp3"]["voice_prompt"] == "A calm, soft-spoken voice."
    assert live_audio.voice_slots(ctx)[0][1] is True
    original_duration = media.audio_duration
    monkeypatch.setattr(media, "audio_duration", lambda path: 1.0)
    assert live_audio.voice_slots(ctx)[0][1] is False
    monkeypatch.setattr(media, "audio_duration", original_duration)
    from backend import sound
    from backend.production import final_sound
    ctx.settings = settings.model_copy(update={"run_mode": "live"})
    await final_sound(BY_ID[29], ctx)
    sound.mix(store.read_json("audio/plan.json"), store.path("audio/final"), {}, 3,
              store.path("audio/final/mix.wav"), live_audio.final_tracks(ctx, {}))

    second = cue_sheet(ctx)[1]
    assert (second["start_s"], second["end_s"], second["line"]) == ("1.000", "3.000", "Approved line")
    assert media.audio_duration(store.path("radio-cut.wav")) == pytest.approx(3)
    assert media.audio_duration(store.path("audio/final/mix.wav")) == pytest.approx(3)
    assert [path for path, _ in requested] == ["/v1/text-to-speech/voice1", "/v1/sound-generation", "/v1/text-to-speech/voice1"]
    assert opts["music_mood"] in requested[1][1]["text"]


@pytest.mark.asyncio
async def test_missing_voice_mapping_stops_before_provider_call(settings, tmp_path, monkeypatch):
    store = FilmStore(tmp_path / "film")
    store.write_text("line-timing.md", "| 01-01 | 1 | dialogue | Speaker | Approved line | 1 |")
    ctx = Context(store, {"options": {}}, settings, None, lambda *a, **k: {})
    monkeypatch.setattr(live_audio, "provider", lambda ctx: pytest.fail("Provider must not be called"))
    with pytest.raises(NeedsUser, match="voice ID"):
        await live_step(BY_ID[7], ctx)


@pytest.mark.asyncio
async def test_seedance_audio_reaches_export(settings, tmp_path):
    from backend.production import finish

    store = FilmStore(tmp_path / "film")
    clip = store.path("clips/shot.mp4")
    clip.parent.mkdir(parents=True)
    media.ff("-f", "lavfi", "-i", "color=s=320x180:d=1", "-f", "lavfi", "-i", "sine=frequency=523:duration=1",
             "-c:v", "libx264", "-c:a", "aac", "-shortest", str(clip))
    store.write_text("cue-sheet.csv", "beat_id,start_s,end_s\n01-01,0,1\n")
    state = {"options": {"audio_source": "seedance", "aspect_ratios": ["16:9"], "end_card": False,
                         "thumbnail": False}, "steps": {"27": {"shots": {
                             "01-01": {"status": "locked", "clip": "clips/shot.mp4"}}}}}
    live = settings.model_copy(update={"run_mode": "live"})
    ctx = Context(store, state, live, None, lambda *a, **k: {})
    await finish(BY_ID[30], ctx)
    export = store.path(state["exports"][0])
    analysis = media.subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(export), "-vn", "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    peak = analysis.stderr.split("max_volume: ")[-1].split()[0]
    assert float(peak) > -30
