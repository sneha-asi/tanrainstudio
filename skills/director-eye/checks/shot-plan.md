# Check — Shot plan (breakdown, blocking, prompts)

**After steps 21–25**, before any generation. Checked against the script, the cue sheet, the locked plates and the locked text.

Inputs: `shotlist/shotlist.html` (or its source data), `shotlist/assets.md`, `shotlist/blocking/`, `script.md`, `cue-sheet.csv`, `plates/register.md`, `style-prefix.md`, `wardrobe-bible.md`, acting profiles, `shotlist/costume-pass.md`. Record format: [verdict-format.md](verdict-format.md).

| ID | Check | Method | Sev |
|---|---|---|---|
| B1 | Every beat in scope maps to at least one shot (by `beat_id`). Unmapped beats are listed. | CODE | BLOCK |
| B2 | Shot lengths match the cue sheet: each shot within ±0.5 s *(tune)* of its beats' slot, and each scene total within ±1 s. | CODE | BLOCK |
| B3 | Every generation fits the model's duration range — [../../tool-stack/references/video-models.md](../../tool-stack/references/video-models.md). Shorter beats are trimmed in assembly. | CODE | BLOCK |
| B4 | Every shot names the plates it uses (by file name), and each named plate exists and is `locked`. | CODE | BLOCK |
| B5 | Every character in a shot has a screen position, depth layer and gaze direction from the approved blocking. | TEXT | BLOCK |
| B6 | Two-character shots state the left/right lock and don't cross the 180° line between consecutive shots unless the blocking marks it as intended. | TEXT | WARN |
| B7 | Each prompt contains the style prefix verbatim (EN, or its locked ZH rendering in Chinese prompts). | CODE | BLOCK |
| B8 | Each character's wardrobe locked phrase (and current variable-state phrasing) appears verbatim in every prompt they're in. Uses costume-designer's costume pass. | CODE | BLOCK |
| B9 | Each speaking character's voice prompt appears verbatim; silent characters have none. | CODE | BLOCK |
| B10 | Prompt blocks are in the assembly order from [../../prompt-foundations/references/locked-text.md](../../prompt-foundations/references/locked-text.md). | CODE | WARN |
| B11 | Each prompt's performance layer is written as objective and behaviour, not stated emotion ("she is sad" fails). | TEXT | WARN |
| B12 | Each prompt passed its own skill's pre-send self-check (seedance-2-pro-director QA list) — logged, not re-run. | CODE | WARN |
| B13 | The user approved the blocking for every scene in scope. | HUMAN | BLOCK |
| B14 | Every prompt that shows the product contains the locked product phrase and its state phrase verbatim, attaches a locked product plate, and quotes the label text exactly where the label is visible. | CODE | BLOCK |
| B15 | The shot breakdown matches the approved storyboard (same beats, same order, same shot count per beat); any change is listed for the user. | CODE | WARN |
| B16 | Story order before spend: [story-order.md](story-order.md) SO1–SO2 — no prompt names an element before its intro beat; locked text that does is reported to the person. | CODE | BLOCK |

**On fail:** B1–B6 go to shotlist-builder. B7, B9, B10 are fixed by re-inserting locked text, never by rewording. B8 goes to costume-designer. B11 goes to acting-director. B14 is fixed by re-inserting the product phrase and plate (product-lock owns the text). B15 goes to shotlist-builder. B12 goes to seedance-2-pro-director.

**Taste notes to show (advisory):** Blocking — [../references/taste-notes.md](../references/taste-notes.md#blocking).
