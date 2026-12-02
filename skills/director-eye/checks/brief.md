# Check — Brief, research and concepts

**After steps 1, 2 and 3.** Checked against the user's prompt and the brand kit as supplied. Nothing downstream may rest on a brand fact the brand didn't give.

Inputs: the user's prompt, `brand/`, `brief.md` ([template](../../brief-intake/references/brief-template.md)), `research/` ([layout](../../trend-research/references/reference-library.md)), `concepts.md` ([format](../../brief-intake/references/concepts.md)), `premise.md`. Record format: [verdict-format.md](verdict-format.md).

## Step 1 — Brief

| ID | Check | Method | Sev |
|---|---|---|---|
| BR1 | Every required field in `brief.md` is filled or explicitly marked as a default: brand, product, audience, key message, call to action, platform(s), length, aspect ratio(s), language, mode. | CODE | BLOCK |
| BR2 | Length is set and within the current maximum for brand films (60 s). Every aspect ratio listed is one the pipeline can export. | CODE | BLOCK |
| BR3 | The brand kit inventory lists what was supplied (logo files, colours, fonts, tone, rules) and what's missing; nothing in it was invented. | TEXT | BLOCK |
| BR4 | Every brand fact in `brief.md` (claims, product details, tone words) traces to the prompt or the brand kit. Untraceable facts are listed. | TEXT | BLOCK |
| BR5 | `brief.md` records which values are defaults, so the user can see what they didn't choose. | CODE | WARN |

## Step 2 — Research

| ID | Check | Method | Sev |
|---|---|---|---|
| RS1 | Every item in `research/` has a source URL, date collected and tags in its `index.csv` row. | CODE | BLOCK |
| RS2 | Research covers the three asks: trends in the brand's category and platform, working hooks, visual references. Missing areas are listed. | CODE | WARN |
| RS3 | Every item is marked inspiration-only; nothing from `research/` is listed as a generation reference or an asset for the output. | CODE | BLOCK |
| RS4 | Findings are recent: trends from the last 90 days unless the brief says otherwise ([trend-research](../../trend-research/SKILL.md)). | CODE | WARN |

## Step 3 — Concepts

| ID | Check | Method | Sev |
|---|---|---|---|
| CO1 | `concepts.md` holds 2 or 3 concepts, each with emotional premise, story, hook idea, where the brand sits, and why it fits. | CODE | BLOCK |
| CO2 | Each premise follows the premise rules: one sentence, emotion not plot, present tense, starts with a person, ends on a feeling ([moodboarding phases](../../moodboarding/references/phases.md)). | TEXT | BLOCK |
| CO3 | Each story fits the target length (current maximum 60 s): one protagonist, one turn, an ending. | TEXT | BLOCK |
| CO4 | The concepts are genuinely different (different emotion, angle or structure), not one idea reworded. | TEXT | WARN |
| CO5 | Each "why it fits" cites a real item in `research/`. | CODE | WARN |
| CO6 | No concept invents brand facts or makes a product claim the brief doesn't support. | TEXT | BLOCK |
| CO7 | **APPROVAL A:** the user picks one concept (or edits one). The approved concept is marked in `concepts.md` and copied to `premise.md`. | HUMAN | BLOCK |

**On fail:** BR1–BR5 and CO1–CO6 go to brief-intake (it asks the user only for what's missing). RS1–RS4 go to trend-research. CO7: the user says what's off and brief-intake offers new options.

**Gate:** concept approved → story starts.
