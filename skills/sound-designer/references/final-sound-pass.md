# Final sound pass (step 29)

Final music, SFX and ambience laid against the locked picture, with the final voices from step 28. The creative mix is the user's (DaVinci Resolve Fairlight or any DAW); this file is the scaffolding.

## Inputs

| Input | From |
|---|---|
| Locked picture | `films/<film>/final/` (video-making) |
| Final voices | `audio/final/voices/` (step 28) |
| Radio cut, as the timing and feel reference | `radio-cut.wav`, `cue-sheet.csv` |
| Sound and tempo per world | `handoff.md` (moodboarding) |

## Layers (build in this order)

| # | Layer | Notes |
|---|---|---|
| 1 | Dialogue | Final voices, cleaned, levelled line to line. Dialogue is the anchor every other layer sits under. |
| 2 | Ambience / room tone | Continuous under every scene; no dead digital silence unless silence is the choice. Change ambience on the cut only when the world changes. |
| 3 | SFX / Foley | Sync to picture now (the radio cut was to time, not to frame). Footsteps, cloth, props, breath. |
| 4 | Music | Replace every temp cue with cleared music, or remove it. |
| 5 | Mix | Balance, space, transitions between worlds. |

Replace every temp asset. Anything still from `audio/temp/` at delivery must have a licence that allows release, recorded in the asset log.

## Loudness and delivery targets

| Delivery | Integrated loudness | True peak |
|---|---|---|
| Social and streaming (YouTube, Instagram, X) | −14 LUFS | ≤ −1 dBTP |
| Festival / theatrical DCP | Follow the festival's spec; commonly mixed by ear at reference level rather than to a LUFS number | per spec |
| Broadcast (EBU R128) | −23 LUFS | ≤ −1 dBTP |

Measure and normalise with ffmpeg: [../../video-making/references/ffmpeg-recipes.md](../../video-making/references/ffmpeg-recipes.md).

## Deliverables

- `audio/final/mix.wav` — 48 kHz, 24-bit, stereo, at the delivery target.
- Stems (dialogue, music, effects) in `audio/final/stems/` — festivals and distributors often ask for them.
- `audio/final/log.md` — every asset with source and licence.

## Check

The final cut, picture and sound together, goes to director-eye's humanize check: [../../director-eye/checks/final-cut.md](../../director-eye/checks/final-cut.md).
