# Check — Final voices and sound

**After steps 28 and 29.** Checked against the locked cue sheet, the locked voice prompts and the locked picture.

Inputs: `audio/final/voices/`, `audio/final/mix.wav` and stems, `cue-sheet.csv`, `characters/<name>/acting-profile.md`, the music and SFX licence log ([final sound pass](../../sound-designer/references/final-sound-pass.md)). Record format: [verdict-format.md](verdict-format.md).

## Step 28 — Final voices

| ID | Check | Method | Sev |
|---|---|---|---|
| FS1 | Every dialogue and voice-over line has a final take, named by its `beat_id`. | CODE | BLOCK |
| FS2 | Each take was generated from the character's locked voice prompt, word for word (prompt text logged with the take). | CODE | BLOCK |
| FS3 | Each take fits its cue-sheet slot within ±10%, without speeding speech up. | CODE | BLOCK |
| FS4 | Every word matches the locked script (speech-to-text compared with `script.md`). | CODE | BLOCK |
| FS5 | The same character sounds like the same person in every line. | HUMAN | WARN |

## Step 29 — Final sound

| ID | Check | Method | Sev |
|---|---|---|---|
| FS6 | The mix runs the full length of the locked picture, starting at frame 0. | CODE | BLOCK |
| FS7 | Integrated loudness and true peak meet the delivery target for each platform in the brief. | CODE | BLOCK |
| FS8 | Every music track and SFX has a licence that allows commercial use, logged with its source. | CODE | BLOCK |
| FS9 | Dialogue stays clear over music and ambience at every line. | HUMAN | WARN |
| FS10 | No temp asset from step 8 remains in the final mix unless its licence allows commercial use. | CODE | BLOCK |

**On fail:** FS1–FS4 and FS6–FS10 go to sound-designer; a voice prompt fault goes to acting-director.

**Taste notes to show (advisory):** Sound — [../references/taste-notes.md](../references/taste-notes.md#sound).

**Gate:** mix approved → assembly (step 30).
