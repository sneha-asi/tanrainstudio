# Storyboard (step 13)

The cheapest full preview of the film: every shot as one still frame, in order, timed to the voice-only cut. It's shown with the moodboard for **APPROVAL C**, before any reference plate or video credit is spent. Problems in story order, pacing, the hook or where the product appears are fixed here, at the cost of a few stills.

## Inputs (all must exist)

- `script.md` and `cue-sheet.csv`, both locked (approval B)
- `style-prefix.md` (in review with the moodboard at the same approval, or already approved)
- `hook.md`: the first 2–3 seconds and the end card's timing
- `brief.md`: aspect ratio(s), length, where the product must appear and whether its label must be legible
- `product/product-bible.md` if it exists yet (product-lock runs at step 17; before that, describe the product from the brief and the brand kit, and mark those frames `product: rough`)

## 1. The breakdown

Write `storyboard/breakdown.md`: one row per shot, using the same fields as the shotlist (Phase 4 in [../SKILL.md](../SKILL.md)) minus plates:

| Field | Content |
|---|---|
| `#` | `<scene>.<n>` |
| `beat_id` | Cue-sheet beat(s) covered |
| Duration | From the cue sheet; rows in a beat add up to the beat |
| Plan | Shot size code ([plan-types.md](plan-types.md)) |
| Camera | Free-form camera note |
| Action | What happens, in English |
| Product | `in frame` / `label legible` / blank |

Guidance for 1-minute brand films (target length from `brief.md`; current maximum 60 s): about 6–12 shots per minute; the first shot (or first two) carries the hook in its first 2–3 seconds; the last beat carries the call to action and leaves time for the end card.

## 2. The frames

One still per row, `storyboard/frames/<#>.png`, generated in **Soul Cinema** at the film's main aspect ratio (default 16:9). lira-image-prompts writes and runs the prompts; this skill hands it, per row: the action, the plan code, the camera note, who and what is in frame, and the style prefix's EN image rendering.

- **Rough is fine.** Characters are described from the brief and concept; their faces don't need to match yet (plates don't exist). The frame proves composition, order and look, not identity.
- **One frame per shot.** A shot whose action changes a lot gets its key moment; the action cell carries the rest.
- **No fix lane here.** A wrong frame is regenerated or its row is adjusted; edits are for locked plates.

## 3. The strip

Present the frames as a strip in shot order, each captioned with `#`, duration and the action line, next to the master board. Show the running total against the cue sheet. If the brief asks for several aspect ratios, mark on the main-ratio frames where a 9:16 or 1:1 reframe would cut important action.

## 4. Approval C

Ask the user to approve the moodboard and the storyboard together. director-eye runs its storyboard items first ([../../director-eye/checks/look.md](../../director-eye/checks/look.md) SB1–SB6). Changes go to the owner:

| The user wants | Goes to |
|---|---|
| Different look | moodboarding (the style prefix); then frames are regenerated |
| Different order, shots, pacing | this skill (breakdown); timing changes that break the cue sheet go back to screenwriter and sound-designer |
| Different hook or end | hook-writer, then this skill |
| One frame redone | lira-image-prompts |

## What carries forward

The approved breakdown is the starting point for steps 21–25: Phase 4 adds plates and the label flag to these rows rather than re-breaking the script. Any later change to the approved rows is listed for the user and checked ([../../director-eye/checks/shot-plan.md](../../director-eye/checks/shot-plan.md) B15). The frames themselves are never used as generation references for final shots: locked plates are.
