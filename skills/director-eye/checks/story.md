# Check — Story, hook and script lock

**After steps 4, 5 and 6.** Checked against the approved concept (`premise.md`) and the brief. The script is the reference for everything after it, so it is checked before it locks.

Inputs: `premise.md`, `brief.md`, `synopsis.md`, `beat-outline.md`, `character-bible.md`, `script.md`, `hook.md`, `line-timing.md` ([format](../../screenwriter/references/timing-and-cutting.md)). Record format: [verdict-format.md](verdict-format.md).

## Step 4 — Synopsis

| ID | Check | Method | Sev |
|---|---|---|---|
| ST1 | `synopsis.md` names its story framework and why it fits ([story frameworks](../../screenwriter/references/story-frameworks.md)). | CODE | BLOCK |
| ST2 | The logline and controlling idea (or the framework's equivalent) say what the approved concept says; nothing contradicts `premise.md`. | TEXT | BLOCK |
| ST3 | Every setup listed has a payoff, and every payoff has a setup. | TEXT | WARN |

## Step 5 — Beat outline, scenes and hook

| ID | Check | Method | Sev |
|---|---|---|---|
| ST4 | Every scene turns a value (+ to −, or − to +). Scenes that turn nothing are listed. | TEXT | BLOCK |
| ST5 | Every scene follows from the one before by cause, not just sequence. | TEXT | BLOCK |
| ST6 | Action lines contain only what a camera can capture and a microphone can record: no inner thoughts, no mood adjectives. | TEXT | WARN |
| ST7 | Each character's speech matches their entry in `character-bible.md` (line length, register, patterns). | TEXT | WARN |
| ST8 | The brand appears the way the brief and concept say it does; the story isn't a product demo unless the brief asks for one. | TEXT | WARN |
| HK1 | *If a hook is requested in `brief.md`:* `hook.md` has a hook for the first 2–3 seconds, tied to a `beat_id` at the start of the script. | CODE | BLOCK |
| HK2 | *If requested:* the hook serves the emotional premise: it opens the story, it doesn't bait and switch. | TEXT | BLOCK |
| HK3 | *If requested:* the hook works with the sound off (the picture or a caption carries it). | TEXT | WARN |

## Step 6 — Timing and lock

| ID | Check | Method | Sev |
|---|---|---|---|
| ST9 | `line-timing.md` exists; every line and beat has a `beat_id` in `<scene>-<beat>` form and an estimate. | CODE | BLOCK |
| ST10 | The estimated total, plus the end card if requested, is within the brief's target length and the current maximum (60 s). | CODE | BLOCK |
| ST11 | `script.md` and `script.docx` match (same scenes, same lines). | CODE | WARN |
| ST12 | The locked script carries a lock date; later edits create a new version instead of changing it silently. | CODE | BLOCK |

**On fail:** ST1–ST12 go to screenwriter; HK1–HK3 to hook-writer. The user approves the script after the voice-only cut ([radio-cut.md](radio-cut.md), APPROVAL B).

**Taste notes to show (advisory):** Pacing — [../references/taste-notes.md](../references/taste-notes.md#pacing).

**Gate:** script locked → scratch voices start.
