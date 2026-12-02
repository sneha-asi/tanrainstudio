# Video generation models

Facts only. How to write video prompts (English and Chinese), camera and blocking: [seedance-2-pro-director](../../seedance-2-pro-director/SKILL.md). How shots are grouped into prompts: [shotlist-builder/references/prompt-density.md](../../shotlist-builder/references/prompt-density.md).

## Routing

| Shot type | Model |
|---|---|
| Opening and establishing shots (place, scale, atmosphere; few or no characters) | Higgsfield **Cinema Studio** (Tan's choice); **in harness v1, Seedance 2.0** until Cinema Studio passes the build's smoke test (milestone M6) |
| Action and dialogue shots (characters, performance, blocking) | **Seedance 2.0** |

## Seedance 2.0

**Modes.** Pick the mode before writing the prompt.

| Mode | Use when |
|---|---|
| **T2V** (text to video) | Only an idea; no images or video |
| **I2V** (image to video) | Animating one still: a character plate, keyframe, product shot or concept frame |
| **R2V** (reference to video) | Combining several references: identity, outfit, object, location, style, composition. **The production default**: locked plates as references |
| **V2V** (video to video) | Transferring motion, camera movement or VFX from an existing clip, extending a clip, or transforming a scene |

**Envelope and duration.**

- One generation is up to **15 seconds**. A 15-second prompt may contain internal cuts (multi-shot) that share its 15 seconds.
- Shortest single generation: **4 seconds** (API range 4–15 s, verified). Beats shorter than 4 s are generated at 4 s and trimmed in assembly.
- Sizing by content: 4–8 s for one strong action · 8–12 s for one action plus a reveal · 12–15 s for 2–3 simple beats · complex fights, chases or transformations → several prompts.

**References.** Images, video and audio can be attached and are labelled in the prompt as Image 1, Image 2, Video 1, Audio 1. Each must be given an explicit role (identity, costume, location, composition, motion only, camera only, rhythm). Maximum per generation (reference-to-video, verified): **9 images, 3 videos, 3 audio files**, all as public URLs ([higgsfield-api.md](higgsfield-api.md)).

**Structure it expects.** Timecoded / multi-shot structure inside one prompt is supported. Prompts open with output settings (duration, aspect ratio, mode, shot count). The production uses two prompt styles: English (single hard shots) and Chinese (the shotlist house pattern), both documented in seedance-2-pro-director.

**Audio.** Generates native audio (ambience, SFX, dialogue) from the prompt's audio layer. In this pipeline, generated audio is a guide only; final sound comes from the sound-designer steps.

**Known behaviour.**

- Follows physical, spatial and photographic instructions far better than mood words.
- Fails transitions, nails states (describe characters already mid-action).
- Drifts identity when a wide shot contains a small low-resolution face. That's why character-developer makes a faceless wide-shot anchor.
- Adds spurious cuts unless the shot count is stated.
- Holds a costume best when the locked phrase sits in the character anchor and the continuity block restates the garment nouns (see [locked-text.md](../../prompt-foundations/references/locked-text.md)).

**Aspect ratio.** Default **16:9**. A film can override it in its style prefix's Technical line (e.g. 9:16 for Reels/TikTok).

## Higgsfield Cinema Studio (video)

Tan's model for opening and establishing shots. Its prompt syntax, camera controls, durations and resolution are confirmed and recorded here when it passes the build's smoke test (milestone M6); until then, harness v1 routes establishing shots to Seedance 2.0. Prompt craft for establishing shots: [seedance-2-pro-director/references/establishing-shots.md](../../seedance-2-pro-director/references/establishing-shots.md).

## Kling

Not in the current stack; notes kept for when it's used.

- Multi-shot uses **Custom Multi-Shot** (separate shot blocks, no timecodes), unlike Seedance's timecoded structure.
- Holds costume better with a short locked phrase (~15–20 words) repeated at both the start and end of the prompt (the Kling variant in the wardrobe bible).

## API access for the harness

Every generation model in this stack runs inside **Higgsfield**: Soul 2.0, Soul Cinema, Cinema Studio (AI Cast and video), and Seedance 2.0, which is a model hosted in Higgsfield. One **Higgsfield API** key therefore covers image and video generation for the harness. Key connected and tested 2 Dec 2026. Endpoints, limits, prices and which models are available: [higgsfield-api.md](higgsfield-api.md).
