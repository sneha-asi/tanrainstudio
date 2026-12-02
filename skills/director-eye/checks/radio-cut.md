# Check — Radio cut (listen with eyes closed)

**After step 9.** Checked against the locked script. Judges whether the story holds and the rhythm is right with sound alone.

Inputs: `radio-cut.wav`, `cue-sheet.csv` (format: [../../sound-designer/references/radio-cut.md](../../sound-designer/references/radio-cut.md#cue-sheetcsv--the-timing-contract)), `script.md`, `line-timing.md`. Record format: [verdict-format.md](verdict-format.md).

| ID | Check | Method | Sev |
|---|---|---|---|
| R1 | `cue-sheet.csv` exists, every row has all required columns, and every `beat_id` matches `<scene>-<beat>` from `line-timing.md`. | CODE | BLOCK |
| R2 | Rows are in time order with no gaps or overlaps, except where `notes` declares one. | CODE | BLOCK |
| R3 | Every dialogue line in the script has exactly one `dialogue` row, and its `audio_file` exists. | CODE | BLOCK |
| R4 | The last row's `end_s` matches the length of `radio-cut.wav` within 0.1 s. | CODE | BLOCK |
| R5 | Total length is within the brief's target length and the current maximum (60 s) (from screenwriter's timing plan). | CODE | BLOCK |
| R6 | No scratch line is more than ±30% off its `line-timing.md` estimate without a note. | CODE | WARN |
| R7 | Every temp asset has a source and licence in `audio/temp/log.md`. | CODE | WARN |
| R8 | **APPROVAL B:** the user approves the script as heard. The rhythm holds with eyes closed: no scene drags, no turn is rushed, the story is followable from sound alone. | HUMAN | BLOCK |

**On fail:** R1–R4, R6, R7 go to sound-designer. R5 and R8 go to screenwriter (step 5 — re-cut or rewrite), then sound-designer re-assembles.

**Taste notes to show (advisory):** Pacing and Sound — [../references/taste-notes.md](../references/taste-notes.md#pacing).

**Gate:** radio cut locked → `cue-sheet.csv` fixes the length of every shot.
