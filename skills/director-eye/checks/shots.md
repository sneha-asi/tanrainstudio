# Check — Generated shots

**After step 27**, per clip, per attempt. Checked against the blocking, the plates and the style prefix: is it continuous with the plates, and does the acting read as human?

Run on 5 frames per clip at 0, 25, 50, 75 and 100% — extraction command in [../../video-making/references/ffmpeg-recipes.md](../../video-making/references/ffmpeg-recipes.md). Record format: [verdict-format.md](verdict-format.md).

## Measured

| ID | Check | Method | Sev |
|---|---|---|---|
| G0 | Before the batch is sent: account balance ≥ the batch's estimated cost (free `estimate` calls, [../../tool-stack/references/higgsfield-api.md](../../tool-stack/references/higgsfield-api.md)), and the total stays inside the approved credit estimate. | CODE | BLOCK |
| G1 | File plays; resolution, fps and aspect ratio match the project spec. | CODE | BLOCK |
| G2 | Clip length ≥ its cue-sheet slot (it can be trimmed, not stretched). | CODE | BLOCK |
| G3 | Face match against the master plate: median similarity over the sampled frames ≥ 0.45 and every sampled face ≥ 0.25 *(tune; calibrated 2 Dec 2026: same person 0.30–0.69, dark side-on frames lowest; a different person 0.05)* — [../tools/face_check.py](../tools/face_check.py), with every other character in the shot passed as `--others`. Faces under 48 px are skipped; fewer than 2 judgeable faces gives no verdict and hands the item to G8/G6 vision checks. | CODE | BLOCK |
| G4 | Face count per frame equals the number of characters the blocking puts in frame. | CODE | BLOCK |
| G5 | No identity jump inside the clip: frame-to-frame face similarity never drops by more than 0.2 *(tune)*. | CODE | BLOCK |
| G18 | No stray text: OCR finds no readable text except what the shot plan allows (e.g. the product label) — [../tools/text_check.py](../tools/text_check.py). | CODE | BLOCK |
| G19 | Colour: the shot's average Lab colour is within ΔE 12 *(tune)* of its beat target in `grade/targets.json` — [../../colourist/tools/colour_stats.py](../../colourist/tools/colour_stats.py). A fail is matched by the colourist, not regenerated. | CODE | WARN |

## Judged from frames

| ID | Check | Method | Sev |
|---|---|---|---|
| G6 | Each character is in the screen third and depth layer the blocking gives them, in the first and last frames. | VISION | BLOCK |
| G7 | Characters don't swap sides during the clip. | VISION | BLOCK |
| G8 | Outfit matches the locked phrase: garment form, colour, distinctive detail, current variable state. | VISION | BLOCK |
| G9 | Damage or state from earlier scenes is still present (it didn't heal). | VISION | BLOCK |
| G10 | Look matches the style prefix: palette, temperature, light direction. | VISION | WARN |
| G11 | No AI artefacts: extra fingers, melting objects, warped architecture, floating props, garbled text. | VISION | BLOCK |
| G12 | The last frame matches the prompt's stated final frame. | VISION | WARN |
| G13 | Eyes look alive: catchlights present, gaze has a target, not a fixed glassy stare. | VISION | WARN |
| G14 | Acting reads as human: a person pursuing something, not posing or mugging — 3 or above on acting-director's performance scale ([../../acting-director/references/quality-control.md](../../acting-director/references/quality-control.md)). Stills only, so a weak signal; the user reviews flagged shots in motion. | VISION | WARN |
| G15 | Product identical to the product sheet wherever it's in frame: shape, colours, materials, logo placement. | VISION | BLOCK |
| G16 | Where the shot plan marks the label as legible, the label text matches the bible (OCR, then string match). Elsewhere, no garbled pseudo-text on the product. | CODE + VISION | BLOCK |
| G20 | Story order and beat contract: [story-order.md](story-order.md) SO3–SO5. | VISION | BLOCK |
| G17 | None of the user's "things to avoid" from `safety.md` appear in frame. | VISION | BLOCK |

**On fail:** shot-doctor reads the failing IDs and frames, names the root cause and picks the cheapest repair that can work (trim, colour match, reference swap, prompt repair, split): [../../shot-doctor/SKILL.md](../../shot-doctor/SKILL.md). Prompt repairs use seedance-2-pro-director's repair loop ([../../seedance-2-pro-director/references/repair-loop.md](../../seedance-2-pro-director/references/repair-loop.md)), locked text untouched. **Cap: 3 attempts per shot**, then mark the shot `needs_user` (needs the user) and move on.
