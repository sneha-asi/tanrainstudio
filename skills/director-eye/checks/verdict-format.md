# Verdict format

Every check item returns one record per attempt, appended to `films/<film>/checks/verdicts.jsonl`. The harness UI streams these live, and the next session resumes from them.

```json
{
  "stage": "shots",
  "target": "shot_03",
  "attempt": 2,
  "check_id": "G3",
  "method": "CODE",
  "severity": "BLOCK",
  "pass": false,
  "value": 0.38,
  "threshold": 0.45,
  "evidence": ["films/<film>/checks/frames/shot_03_a2_050.png"],
  "note": "Face drifts at the midpoint, similarity 0.38 to plates/characters/mira/master.png",
  "time": "2026-12-02T15:42:10+05:30"
}
```

| Field | Values |
|---|---|
| `stage` | `look`, `radio-cut`, `plates`, `shot-plan`, `shots`, `final-cut`, `ai-film-pitch-deck` |
| `target` | What was checked: plate file name, shot ID, slide number, or `film` |
| `attempt` | 1, 2, 3 … (shots cap at 3, then `needs_user`) |
| `check_id` | Item ID from the stage's check list (e.g. `S1`, `G3`) |
| `method` | `CODE`, `VISION`, `TEXT`, `HUMAN` |
| `severity` | `BLOCK` or `WARN` |
| `pass` | `true`, `false`, or `null` when skipped (no locked reference) |
| `value`, `threshold` | Numbers for `CODE` checks; `null` for the rest |
| `evidence` | Paths to the frames, files or excerpts the verdict rests on |
| `note` | One line: the measured fact, or the model's one-line reason |

**Vision and text checks:** ask the model for exactly this shape per `check_id` in strict JSON. No free-text review.

**Stage result:** a stage passes when no `BLOCK` item has `pass: false` on the latest attempt. `WARN` failures are shown but don't stop the stage.
