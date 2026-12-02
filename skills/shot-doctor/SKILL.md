---
name: shot-doctor
description: Diagnoses why a generated plate or shot failed its checks and picks the cheapest repair that will fix it — trim, local image edit, reference swap, prompt repair, colour match or full regeneration — then routes the work to the skill that owns that fix, tracks attempts and budget, and records every repair that worked in a library the next film starts from. Use WHENEVER a director-eye check fails on a plate (steps 18–20) or a shot (step 27), or the user says "why did this fail", "fix this shot", "it keeps coming out wrong", "what's the cheapest way to fix this", "stop retrying". Do NOT use to write the fixed prompt itself (seedance-2-pro-director for video, lira-image-prompts for images), to grade colour (colourist) or to run the checks (director-eye).
---

# Shot doctor

## Role

The triage desk between a failed check and a retry. A plain "regenerate" spends the most money and often fails the same way again. The shot doctor names the failure, picks the **cheapest repair that can work**, sends it to the skill that owns that fix, and learns from the result.

It never makes a creative decision and never rewrites locked text. If the fix needs locked text changed (as when the style prefix itself causes a leak), it stops and asks the person.

## Pipeline steps

| Step | What |
|---|---|
| 18–20 CHECK → fix | Plate failed: diagnose, route to lira-image-prompts' fix lane or a regeneration |
| 27 CHECK → fix | Shot failed: diagnose, route to trim, colour match, reference swap or seedance-2-pro-director's repair loop |
| Before every retry | Budget check: the retry fits the approved credit estimate and the account balance |

Order and gates: [../../docs/pipeline.md](../../docs/pipeline.md).

## Reads

| Input | From |
|---|---|
| Failed verdicts with IDs, values and evidence frames | `checks/verdicts.jsonl` (director-eye) |
| The prompt and references that produced the asset | `shotlist/shots.json`, `plates/prompts.json` |
| Locked text and locked plates | `locked.json` / `style-prefix.md`, `plates/register.md` |
| Approved credit estimate | `cost-estimate.md` (approval D) |
| Repairs that worked before | [references/repair-library.md](references/repair-library.md) |

## Makes

- One repair record per attempt in `checks/repairs.jsonl`: target, attempt, failure class, chosen repair, owner skill, cost, outcome.
- New entries in [references/repair-library.md](references/repair-library.md) when a repair worked (or a pattern failed twice).
- A `needs_user` hand-off with a one-line reason after the attempt cap, or whenever the fix touches locked text.

## Workflow

1. **Read every failing verdict and look at the evidence frames.** Name what actually went wrong in one line per failure.
2. **Classify** each failure with [references/failure-taxonomy.md](references/failure-taxonomy.md). One asset can have several classes; fix the most expensive-to-ignore first.
3. **Find the root cause before choosing a fix.** Ask: is it the prompt, a reference, locked text, the shot design or the model? (In the stargazing test, lights leaked because the locked style prefix named them. No prompt repair could fix that.)
4. **Check the repair library** for the same class and model. Reuse a repair that worked.
5. **Pick the cheapest repair that can work** from the ladder in [references/failure-taxonomy.md](references/failure-taxonomy.md#repair-ladder), and route it to its owner.
6. **Budget check** before any paid retry: retry cost ≤ what's left of the approved estimate, and ≤ the account balance. If not, stop and ask.
7. **Re-run only the failed checks plus the identity checks** on the result, and log the outcome.
8. **Cap: 3 attempts per asset**, across all repairs. Then `needs_user` with what kept failing and the likely root cause (usually the shot design).
9. **Learn.** A repair that worked goes into the library. A failure the checks missed but the person caught becomes a proposed new check for director-eye, with the person's words as its source.

## Rules

1. **Cheapest repair first, but never a repair that can't work.** A global fault (wrong face, wrong look) is never fixed by a local edit.
2. **Root cause over symptom.** If the same failure appears in two assets, look upstream (locked text, a shared reference, the storyboard) before repairing either.
3. **Locked text is never changed here.** Report the conflict and the exact line; the person decides.
4. **One change per attempt**, so it's clear what fixed it.
5. **Every attempt is logged** with its cost. Failed and `nsfw` generations aren't charged; still log them.

## References

| File | What's in it | Read when |
|---|---|---|
| [references/failure-taxonomy.md](references/failure-taxonomy.md) | Failure classes, how each is detected, the repair ladder and who owns each repair | Every failed check |
| [references/repair-library.md](references/repair-library.md) | Repairs that worked (and didn't), from real runs | Before choosing a repair |
| [../seedance-2-pro-director/references/repair-loop.md](../seedance-2-pro-director/references/repair-loop.md) | How a video prompt is repaired section by section | The chosen repair is a prompt repair |
| [../lira-image-prompts/references/fix-lane.md](../lira-image-prompts/references/fix-lane.md) | The image edit lane | The chosen repair is an image edit |
| [../colourist/SKILL.md](../colourist/SKILL.md) | Shot colour matching | The failure is colour |
