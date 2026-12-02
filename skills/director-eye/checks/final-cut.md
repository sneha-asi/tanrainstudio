# Check — Final cut (humanize)

**After step 30.** Checked against everything above. The last pass: do rhythm, picture and sound feel made by a person, not generated?

Inputs: `final/` (every export), `brief.md` (length, aspect ratios, platforms), `hook.md` (captions, end card), `cue-sheet.csv`, `audio/final/`, every shot's latest verdicts, colour board swatches. Detection commands (black and frozen frames, loudness): [../../video-making/references/ffmpeg-recipes.md](../../video-making/references/ffmpeg-recipes.md). Record format: [verdict-format.md](verdict-format.md).

| ID | Check | Method | Sev |
|---|---|---|---|
| F1 | Total length matches the radio cut within ±1 s; each shot's in and out points within ±2 frames of its cue. | CODE | BLOCK |
| F2 | Every shot in the cut is a version that passed the shots check (or was approved by the user). | CODE | BLOCK |
| F3 | No black, frozen or duplicate frames at cut points. | CODE | BLOCK |
| F4 | Audio aligned: picture and mix start together; every dialogue line falls inside its shot. | CODE | BLOCK |
| F5 | Loudness meets the delivery target (e.g. −14 LUFS integrated for social) — [../../sound-designer/references/final-sound-pass.md](../../sound-designer/references/final-sound-pass.md). | CODE | WARN |
| F6 | Continuity across cuts: the same character has matching face, outfit and state on both sides of each cut. | CODE + VISION | BLOCK |
| F7 | Grade consistency: at every cut, ΔE between the last and next frame ≤ 10 *(tune)* unless `grade/targets.json` marks a planned light change; whole-film palette inside the colour board — [../../colourist/tools/colour_stats.py](../../colourist/tools/colour_stats.py). | CODE | WARN |
| F8 | Screen direction holds across cuts (a character exiting right enters the next shot from the left). | VISION | WARN |
| F9 | No scratch or temp audio left, unless its licence allows release. | CODE | BLOCK |
| F11 | Every export the brief asks for exists (each aspect ratio and length), and every export is within the brief's target length and the current maximum (60 s). | CODE | BLOCK |
| F12 | *If captions are requested in `brief.md`:* captions match `hook.md` word for word, are timed to the cue sheet, and sit inside the safe zone for each aspect ratio. | CODE + VISION | BLOCK |
| F13 | *If an end card is requested:* the end card shows the brand's logo from the kit and the call to action from the brief, for its full planned duration. | VISION | BLOCK |
| F14 | *If a hook is requested:* the hook lands in the first 2–3 seconds of every export (reframed versions included). | VISION | WARN |
| F15 | Product continuity across cuts: same product, same state sequence as the script. | VISION | BLOCK |
| F16 | Story order and clarity on the assembled film: [story-order.md](story-order.md) SO6–SO8 (stranger test, emotional arc, screen direction). | VISION | BLOCK |
| F10 | Humanize: the user watches the cut. Does it feel made by a person? | HUMAN | BLOCK |

**On fail:** F1–F4 and F11 are fixed in assembly (video-making). F12–F14 go to hook-writer (copy) or video-making (burn-in, timing, reframing). F5, F9 go to sound-designer. F6–F8 send the named shot back to the shots stage. F15 sends the named shot back to the shots stage. F10: the user names the shots or passages to redo.

**Then run** [brand-compliance.md](brand-compliance.md) on the finished film.

**Taste notes to show (advisory):** Pacing, Sound, Color — [../references/taste-notes.md](../references/taste-notes.md).
