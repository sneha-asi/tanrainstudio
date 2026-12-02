# Check — Pitch deck

**After step 31.** Checked against the premise and story, and against the show-vs-protect rules in [../../ai-film-pitch-deck/references/show-vs-protect.md](../../ai-film-pitch-deck/references/show-vs-protect.md).

Inputs: `release/deck.pptx` (text and images extracted), `premise.md`, `synopsis.md`, `script.md`, all stored locked text and prompts. Record format: [verdict-format.md](verdict-format.md).

| ID | Check | Method | Sev |
|---|---|---|---|
| P1 | No prompt text anywhere in the deck (style prefix, locked phrases, voice prompts, prompt fragments). Exact-match scan against every stored prompt. | CODE | BLOCK |
| P2 | Logline, theme and character descriptions say what the premise and script say: nothing invented, nothing contradicted. | TEXT | BLOCK |
| P3 | The synopsis stops before the resolution: no ending, twist or climax given away. | TEXT | BLOCK |
| P4 | The story leads; tools appear on one capability slide only; no "first AI film" or model-list headline. | TEXT | WARN |
| P5 | No step-by-step workflow: the pipeline appears at category level only. | TEXT | BLOCK |
| P6 | Budget, team and ask are the user's real figures, or clearly labelled placeholders. | TEXT + HUMAN | BLOCK |
| P7 | Every image is one of the locked plates or generated frames, or a labelled placeholder. | CODE | BLOCK |
| P8 | The deck matches its reader: a festival deck has no budget, no ask and no model list. | TEXT | BLOCK |

**On fail:** ai-film-pitch-deck rewrites the failing slide only.
