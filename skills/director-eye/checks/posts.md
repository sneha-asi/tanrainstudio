# Check — Posts

**After step 32.** Checked against the locked script, the brief and the show-vs-protect rules.

Inputs: `release/posts/`, `script.md`, `brief.md`, [show-vs-protect](../../ai-film-pitch-deck/references/show-vs-protect.md). Record format: [verdict-format.md](verdict-format.md).

| ID | Check | Method | Sev |
|---|---|---|---|
| PO1 | No prompt text, locked text or step-by-step method appears in any post (exact-match scan against stored prompts). | CODE | BLOCK |
| PO2 | Posts lead with the story, not the tools; no "made entirely with AI" headline. | TEXT | WARN |
| PO3 | No post gives away the ending. | TEXT | WARN |
| PO4 | Every product or brand claim matches the brief. | TEXT | BLOCK |
| PO5 | Each post fits its platform's length and format. | CODE | WARN |
| PO6 | The voice is the user's own (from their samples); if no samples exist, the post is marked draft. | TEXT | BLOCK |

**On fail:** tanrain-repurpose rewrites the failing post only.
