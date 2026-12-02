# Decision log

Every creative decision in a film is recorded, with who made it. This is the proof that **the AI never decides; the person always chooses**, in every mode ([modes](../../../docs/pipeline.md#modes)).

File: `films/<film>/decision-log.jsonl`, one JSON object per line, appended, never edited. A changed decision is a new line that supersedes the old one.

## Record

```json
{
  "step": 3,
  "decision": "Concept for the film",
  "mode": "assisted",
  "options_offered": ["Concept 1 — First Light", "Concept 2 — Old Hands", "Concept 3 — The Long Way"],
  "chosen": "Concept 2 — Old Hands (edited: ending moved to the shop)",
  "author": "person",
  "approved_by": "the user's name or role",
  "timestamp": "2026-12-02T15:42:00+05:30",
  "locks": ["concepts.md", "premise.md"]
}
```

| Field | Meaning |
|---|---|
| `step` | Pipeline step number ([pipeline](../../../docs/pipeline.md)) |
| `decision` | What was decided, in a few words |
| `mode` | `socratic` (the skill only asked), `assisted` (the skill offered options, the person chose or edited), `automated` (ran from locked inputs, no creative choice) |
| `options_offered` | Assisted mode only: the options shown, in order |
| `chosen` | What was chosen, including any edit the person made |
| `author` | `person` for every creative decision; `harness` only for automated steps |
| `approved_by` | Who approved it |
| `timestamp` | ISO 8601 with time zone |
| `locks` | Files this decision locked, if any |

## Rules

1. **Every approval writes a line:** A (concept), B (script), C (look and storyboard), D (go-ahead with credit estimate), plus every lock (style prefix, wardrobe phrases, voice prompts, product bible, each plate).
2. **A creative decision with `author: "harness"` is a BLOCK.** director-eye fails the stage and asks the person to choose. Creative decisions are: premise, concept, story, script, look, references, characters, wardrobe, voice, product presentation, hook, captions, end card copy.
3. **Automated steps may log `author: "harness"`** only for work that follows from locked inputs (sheet generation, prompt assembly, assembly, checks).
4. **Assisted mode records what was offered,** so anyone can see the person chose between real options and wasn't steered to one.
5. The log is private to the project, like prompts. It is never shown in a deck or post.
