# Check — Look and storyboard

**After steps 10–13.** Checked against the brief, the brand kit, the approved concept, the research references and the user's own references; **the user approves this one (APPROVAL C)**. The automated items only catch obvious faults before the user sees it.

Inputs: `style-prefix.md`, `handoff.md`, `boards/`, colour board swatches, `storyboard/`, `cue-sheet.csv`, `brief.md`, `brand/`, `research/`, `concepts.md`. How each method runs: [../SKILL.md](../SKILL.md#workflow--running-a-check). Record format: [verdict-format.md](verdict-format.md).

| ID | Check | Method | Sev |
|---|---|---|---|
| M10 | Exactly three creative parents, each in a different role (emotional, visual, atmosphere), each with a concrete reason; single striking frames are labelled temperature references, not parents (step 10). | TEXT | BLOCK |
| M1 | Every style-prefix field (Style, Cinematography, Lighting, Color, Camera, Skin, Acting, Physics, Composition, Continuity, Technical, Audio) is filled or explicitly marked OPEN. | CODE | BLOCK |
| M2 | Each prefix line traces to a source: the user's words or references, the brand kit, the approved concept, a research reference the user kept, or a locked board. Untraceable lines are listed. | TEXT | BLOCK |
| M3 | The prefix names no cinematographer, director or film the user didn't lock as a creative parent. | TEXT | BLOCK |
| M4 | Technical baselines (resolution, fps, "photoreal") are labelled as defaults, not moodboard decisions. | TEXT | WARN |
| M5 | Colour words agree with the colour board swatches (no warm hues if the board is cold, and the reverse). | VISION | WARN |
| M6 | Arcs are written as arcs: where the boards shift across acts or worlds, the prefix states the shift. | TEXT | WARN |
| M7 | Every phase closed with verified images (moodboarding Rule 2): each board folder exists and has a behaviour brief. | CODE | BLOCK |
| M11 | The prefix names no story object or element from `setups.csv` (props, lights, wounds that appear at a beat): it describes light and look only. Story objects belong in the shot prompts of their beats — [../tools/story_order_lint.py](../tools/story_order_lint.py) on the prefix. | CODE | BLOCK |
| M9 | Brand kit colours, typography mood and tone appear in the prefix wherever the brief requires brand presence, and nothing in the prefix contradicts the brand kit. | TEXT | BLOCK |

## Storyboard

| ID | Check | Method | Sev |
|---|---|---|---|
| SB1 | Every beat in the cue sheet has at least one storyboard frame (by `beat_id`). | CODE | BLOCK |
| SB2 | Storyboard shot lengths add up to the cue sheet within ±0.5 s per beat *(tune)*. | CODE | BLOCK |
| SB3 | *If a hook is requested in `brief.md`:* the first 2–3 seconds show the hook as written in `hook.md`. | TEXT + VISION | BLOCK |
| SB4 | Frames follow the style prefix: palette and temperature match the colour board. | VISION | WARN |
| SB5 | The product appears in the shots the brief and script call for, and at least one frame gives the label enough of the frame to be legible when the brief requires it ([../../product-lock/references/product-sheet.md](../../product-lock/references/product-sheet.md)). | TEXT + VISION | BLOCK |
| SB6 | *If an end card is requested:* the final beat carries the call to action and leaves room for the end card. | TEXT | WARN |

## Approval

| ID | Check | Method | Sev |
|---|---|---|---|
| M8 | **APPROVAL C:** the user approves the moodboard, the style prefix and the storyboard. | HUMAN | BLOCK |

**On fail:** M1–M7 and M9 go back to moodboarding with the failing lines. SB1–SB2 and SB5–SB6 go to shotlist-builder; SB3 to hook-writer and shotlist-builder; SB4 to lira-image-prompts. M8: the user says what's off; the board, prefix or storyboard is rebuilt.

**Taste notes to show (advisory):** Colour — [../references/taste-notes.md](../references/taste-notes.md#color).

**Gate:** every board collected and verified, style prefix and storyboard approved → the prefix becomes locked text, and the approved storyboard breakdown is what shotlist-builder builds on at steps 21–25 ([../../prompt-foundations/references/locked-text.md](../../prompt-foundations/references/locked-text.md)).
