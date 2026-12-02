---
name: colourist
description: Keeps colour consistent across an AI film. Turns the approved look into a colour target per beat, measures every plate and shot against its target and against the shots it cuts to (CIE Lab, Delta E), matches shots automatically with a per-shot 3D LUT in ffmpeg, and applies one film-wide finishing pass (look LUT and grain) so the assembly reaches the person already consistent. Use WHENEVER shots don't match each other, a shot looks off from the approved look, there's a colour jump at a cut, or the user says "match the shots", "the colour is inconsistent", "this shot is too warm/grey/bright", "apply the look", "add grain". Do NOT use for the creative grade (the person does it in DaVinci Resolve), to design the look (moodboarding) or to judge story or faces (director-eye).
---

# Colourist

## Role

AI video models each apply their own grade, so two shots of the same night can come out in different colours. The colourist measures that drift in numbers and corrects it before assembly. It **matches**, it doesn't **design**: the look comes from the approved style prefix and storyboard, and the creative grade stays with the person.

## Pipeline steps

| Step | What |
|---|---|
| 13 (after approval C) | Write `grade/targets.json`: one colour target per beat, measured from the approved storyboard frame, plus the planned light changes between beats |
| 18–20 CHECK (support) | Measure plates against the colour board (checks S7, S8) |
| 27 CHECK (support) | Measure each shot against its beat target (G19); match failing shots (repair rung 2 for shot-doctor) |
| 30 (before assembly) | Match every shot, check every cut (F7), apply the film-wide look LUT and grain |

Order and gates: [../../docs/pipeline.md](../../docs/pipeline.md).

## Reads

| Input | From |
|---|---|
| Approved storyboard frames, one per beat | `storyboard/` (shotlist-builder, approval C) |
| Style prefix and its colour arc | `style-prefix.md` (moodboarding) |
| Colour board swatches | `boards/` (moodboarding) |
| Passing clips and the edit order | `clips/`, `cue-sheet.csv` |

## Makes

| File | What |
|---|---|
| `grade/targets.json` | Per beat: target Lab (L, a, b, contrast), source frame, and whether the cut into this beat is a planned light change |
| `grade/<shot>.cube` | The shot's matching LUT |
| `grade/<shot>_matched.mp4` | The matched clip, for assembly |
| Verdicts G19, F7 | In `checks/verdicts.jsonl` |

## Workflow

1. **Targets.** Measure each approved storyboard frame with `tools/colour_stats.py`. Mark beats where the story changes the light (in the stargazing film: torch dies, lights on, lights off). A cut into one of those may jump; others may not. Details: [references/colour-targets.md](references/colour-targets.md).
2. **Measure** each shot against its beat target (G19) and each cut (F7).
3. **Match** a shot outside the threshold: `tools/colour_match.py` builds a LUT that moves the shot's colour toward the target at strength 0.5–0.7, then ffmpeg applies it. Re-measure.
4. **Look check by eye.** Pull one before/after frame and look at skin. If skin turns grey or blue, lower the strength: faces matter more than the number.
5. **Film-wide pass** (step 30): one look LUT from the colour board, then light grain to unify AI textures — recipes in [references/colour-targets.md](references/colour-targets.md#film-wide-pass).
6. **Hand over** the matched assembly. The person does the creative grade.

## Rules

1. **Match to the approved look, never to taste.** Targets come from frames the person approved.
2. **Planned light changes are not errors.** Only unplanned jumps fail F7.
3. **Gentle by default** (strength ≤ 0.7). A full match flattens the shot's own light and hurts skin.
4. **Every correction is a file** (`.cube`), so it can be inspected, reused or dropped.
5. **Numbers decide pass/fail; eyes decide the strength.**

## References

| File | What's in it | Read when |
|---|---|---|
| [references/colour-targets.md](references/colour-targets.md) | How targets are set, thresholds, the film-wide pass | Every run |
| [tools/colour_stats.py](tools/colour_stats.py) | Measures shots against targets and across cuts (CIE Lab, Delta E) | G19, F7 |
| [tools/colour_match.py](tools/colour_match.py) | Builds a per-shot matching LUT | A shot fails G19 |
| [../video-making/references/ffmpeg-recipes.md](../video-making/references/ffmpeg-recipes.md) | Frame extraction, conform, join | Assembly |
