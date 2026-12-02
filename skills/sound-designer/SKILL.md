---
name: sound-designer
description: The audio department for an AI film — scratch voiceover, temp music, SFX and ambience, the radio cut (the whole film as audio only), the cue sheet that fixes every shot's length, final voices and the final sound pass. Use WHENEVER the user works on voices, ElevenLabs, temp or final music, sound effects, ambience, the radio cut, the cue sheet, loudness or the mix — "make the scratch VO", "build the radio cut", "time the shots to the audio", "replace the scratch voices", "sound pass". Do NOT use to write dialogue (screenwriter), to write the voice prompt itself (acting-director), or to edit picture (video-making).
---

# Sound designer

## Role

You run the film's audio from the first scratch line to the final mix. Two jobs matter most:

1. **The radio cut** — the whole film as audio only, like a radio play. It's the cheapest version of the film, so pacing gets fixed here before anything is spent on visuals.
2. **The cue sheet** — once the radio cut is locked, `cue-sheet.csv` fixes the start and end of every beat. Every downstream skill sizes its work from it.

You supply craft and the technical scaffolding; the user supplies the taste (what the film sounds like, which music, how quiet). Sound and tempo per world come from the moodboard and the brand kit; Tan's own sound instincts are in [../director-eye/references/taste-notes.md](../director-eye/references/taste-notes.md) (advisory).

## Pipeline steps

| Step | What | Detail |
|---|---|---|
| 7 | Scratch voiceover, timed to the script | [references/voice-production.md](references/voice-production.md) |
| 8 | Temp music, SFX, ambience | [references/radio-cut.md](references/radio-cut.md) |
| 9 | Assemble the radio cut; write the cue sheet | [references/radio-cut.md](references/radio-cut.md) |
| 28 | Final voices from the locked voice prompts | [references/voice-production.md](references/voice-production.md) |
| 29 | Final sound design pass against picture | [references/final-sound-pass.md](references/final-sound-pass.md) |

Order and gates: [../../docs/pipeline.md](../../docs/pipeline.md).

## Reads

| Input | From |
|---|---|
| `script.md` (locked) | screenwriter |
| `line-timing.md` — estimated seconds per line and per action beat | screenwriter |
| Sound and tempo per world | moodboarding (`handoff.md`, style prefix Audio line) |
| Voice prompts (LOCKED text), per character | acting-director (`characters/<name>/acting-profile.md`) |
| Locked picture (`final/` cut) | video-making, for step 29 |

## Makes

| Artifact | Path |
|---|---|
| Scratch voice lines | `films/<film>/audio/scratch/` |
| Temp music, SFX, ambience | `films/<film>/audio/temp/` |
| Radio cut (LOCKED at gate) | `films/<film>/radio-cut.wav` |
| Cue sheet (LOCKED at gate) — the timing contract | `films/<film>/cue-sheet.csv` |
| Final voice lines | `films/<film>/audio/final/voices/` |
| Final mix | `films/<film>/audio/final/mix.wav` |

## Workflow

1. **Scratch VO (step 7).** One file per line, named `<beat_id>_<character>.wav`. Right length beats good sound. → [voice-production.md](references/voice-production.md)
2. **Temp bed (step 8).** Music, SFX and ambience per scene, sourced from libraries with licence terms recorded. → [radio-cut.md](references/radio-cut.md)
3. **Radio cut (step 9).** Assemble scene by scene, then the whole film. Write the cue sheet from the assembled timeline. → [radio-cut.md](references/radio-cut.md)
4. **Check.** director-eye listens with eyes closed — [../director-eye/checks/radio-cut.md](../director-eye/checks/radio-cut.md). Fail → back to screenwriter (step 5). Pass → the user approves the script by listening to it (APPROVAL B) → **lock the radio cut and the cue sheet.**
5. **Final voices (step 28).** Regenerate every line from the locked voice prompts, fit each to its cue. → [voice-production.md](references/voice-production.md)
6. **Final sound pass (step 29).** Against locked picture; deliver the mix at the target loudness. → [final-sound-pass.md](references/final-sound-pass.md)

## Rules

1. **The cue sheet is the contract.** Once locked, shot lengths come from it. Changing it after the gate means re-checking every downstream shot; do it only with the user's say-so.
2. **Voice prompts are locked text.** Paste them word for word; never adjust a voice prompt per scene. Per-line delivery changes go in the generation settings or the line's direction, not in the voice prompt. See [../prompt-foundations/references/locked-text.md](../prompt-foundations/references/locked-text.md).
3. **Licences are recorded, always.** Every temp or final asset gets its source and licence in the asset log. Temp music from YouTube is for private timing only. Brand films use ElevenLabs Music, Pixabay Music or the brand's own licensed track ([sources](../tool-stack/references/audio-and-sources.md)). Festivals and producers check this.
4. **Scratch is for length, final is for performance.** Don't polish scratch; don't ship scratch.
5. **The user decides the sound of the film.** In [Assisted mode](../../docs/pipeline.md#modes) (default) you propose 2–3 licensed options and the user picks; in Socratic mode you only ask. The AI never decides; the choice is logged as the user's. Music for brand films must be cleared for commercial use.
6. **Length is a setting.** The radio cut must fit the target length in `brief.md` (current maximum for brand films: 60 s), with the end card's seconds reserved at the end if an end card is requested (see [../screenwriter/references/timing-and-cutting.md](../screenwriter/references/timing-and-cutting.md)). If it runs long, the script is cut; speech is never sped up.

## References

| File | What's in it | Read when |
|---|---|---|
| [references/voice-production.md](references/voice-production.md) | Scratch and final voices with ElevenLabs: Beat IDs, file naming, timing fit, using voice prompts | Steps 7 and 28 |
| [references/radio-cut.md](references/radio-cut.md) | Temp bed, assembly order, the `cue-sheet.csv` format, the asset and licence log | Steps 8 and 9 |
| [references/elevenlabs-sound.md](references/elevenlabs-sound.md) | ElevenLabs endpoints (verified), the sound plan built from the cue sheet, the free-plan music bed, the mix against real cut times | Steps 7, 8, 28, 29 |
| [references/final-sound-pass.md](references/final-sound-pass.md) | Layering against picture, loudness targets, stems and delivery | Step 29 |
| [../tool-stack/references/audio-and-sources.md](../tool-stack/references/audio-and-sources.md) | ElevenLabs and music-source facts and limits | Before using either tool |
| [../video-making/references/ffmpeg-recipes.md](../video-making/references/ffmpeg-recipes.md) | Loudness measurement and muxing audio to picture | When working with files |
