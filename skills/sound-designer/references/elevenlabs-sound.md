# ElevenLabs sound: ambience, effects, music bed and voices for the film

How the harness turns the locked cue sheet into the film's sound with ElevenLabs (steps 7, 8, 28, 29), so the story can be *heard*: what each beat sounds like, where the music lifts and drops, and every spoken line. Facts verified against the live API on 2 Dec 2026 with the project key.

## Endpoints (verified 2 Dec 2026)

| Use | Call | Notes |
|---|---|---|
| Account and plan | `GET /v1/user/subscription` | Free. Our key: free tier, 10,000 credits a month |
| Ambience and effects | `POST /v1/sound-generation` `{text, duration_seconds, prompt_influence}` → MP3 44.1 kHz stereo | Works on the free tier. Tested: 6.0 s of dusk forest, birds and gravel footsteps |
| Music | `POST /v1/music` `{prompt, music_length_ms}` | **Paid plans only**: free tier returns `402 paid_plan_required`, not charged. On free: a music bed from `sound-generation` (below), or a licensed track picked by the person |
| Voices | `POST /v1/text-to-speech/{voice_id}` `{text, voice_settings}` | One call per line, settings from the locked voice prompt ([voice-production.md](voice-production.md)) |

The key goes only in the `xi-api-key` header (injected by the network proxy in the cloud environment, from an environment variable on a laptop).

**Licence:** sound made on the **free plan is for non-commercial use with attribution** to ElevenLabs. Fine for a demo; a brand film needs a paid plan before release. Every file goes into `asset-log.jsonl` with its source, prompt, plan and licence note (FS8, BC11).

## The sound plan: where the words come from

Nothing is invented. Every prompt is built from what the person already approved:

| Layer | Source | Prompt is |
|---|---|---|
| Ambience and effects, one per beat | the `notes` column of `cue-sheet.csv` (e.g. "torch click-buzz then silence") | the beat's sound notes without the music cues, plus the place from the shot plan |
| Music bed | the brief's `music_mood` and the music cues in the notes ("music starts low", "drops out", "returns warm", "swells", "resolves") | instrumental only, the mood words, and the cue for that section |
| Dialogue and voiceover | the locked script's lines (`cue-sheet.csv` rows of type `dialogue` or `voiceover`) and each character's locked voice prompt | the line, word for word |

**A wordless film has no voices.** The harness never writes lines: if the person wants the story spoken, the lines come from the screenwriter step and the person's approval, and then this file voices them.

## Music bed on the free plan

The music cues split the film into sections where the music plays or rests. Each playing section gets one `sound-generation` call (up to 22 s each), prompt = "instrumental music, no vocals, " + mood + the section's cue words. Sections are placed on their beats and cross-faded (0.5 s) so the music never stops dead at a picture cut ([../../video-making/references/cutting-and-continuity.md](../../video-making/references/cutting-and-continuity.md), rule 3).

## Mix (step 29, against locked picture)

1. Effects and ambience on their beats; each beat's ambience starts 0.3 s before its picture cut (J-cut), action effects exactly on the beat.
2. Music under everything at about −8 dB relative to effects, faded in at the first section and out over the last 2 s.
3. Dialogue, when there is any, on top; music ducks under it.
4. Loudness: −14 LUFS integrated, −1.5 dBTP for social ([final-sound-pass.md](final-sound-pass.md)).

## Recorded example (stargazing, 2 Dec 2026)

Wordless film, so no voices. Five beat ambiences from the cue-sheet notes and two music sections (beats 01 and 03–05; the music "drops out" in 02 as the cue sheet asks) were made with `sound-generation` on the free tier and saved to the replay fixtures (`fixtures/replay/stargazing/audio/`), so the replay demo has sound at no cost.


## Locked voice prompt and the API voice ID

ElevenLabs text-to-speech accepts a saved voice ID and the spoken text. Approve a voice against the locked acting-profile description first, then assign that voice ID to its speaker. For a custom voice, Voice Design takes the description verbatim and returns previews for the person to choose from. The harness records the ID, locked description and exact line alongside each take. Scratch can use an approved stock voice before the acting profile exists. Final speech checks compare measured MP3 duration to the approved cue slot (FS3).

The live temporary sound step makes the planned ambience and instrumental sections once. The radio cut and final export reuse those assets. Final dialogue sits at its beat's assembled start, with sidechain ducking on the music.
