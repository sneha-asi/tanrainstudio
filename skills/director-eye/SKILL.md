---
name: director-eye
description: The checker and humanizer — runs every pass/fail check in the pipeline (radio cut, look and storyboard, plates, shot plan, brand compliance, generated shots, final cut, pitch deck), stages the four user approvals, and holds Tan's own directorial taste notes distilled from her film reviews. Use WHENEVER work needs judging against what is already locked: "check these plates", "does this shot match", "is the product right", "is this brand-safe", "review the radio cut", "is the cut human", "run the gate", "why did this fail", or when directing, editing or writing prompts and Tan's craft instincts should be consulted. Do NOT use to create content — it checks against locked inputs and reports; fixes are routed to the owning skill.
---

# Director-eye

## Role

Two jobs:

1. **Checker.** Every gate in the pipeline runs one of the check lists in `checks/`. Each item is one yes/no question with a named method, so it can be run, logged and shown live. Nothing here invents creative content: every check compares an output against something already locked (by the user's approval, the brief or the brand kit).
2. **Humanizer and taste library.** [references/taste-notes.md](references/taste-notes.md) holds Tan's own directorial instincts, distilled from her film reviews. They're shown beside the relevant stage as reminders — **advisory, never pass/fail.**

## Pipeline checks

Every step of [the pipeline](../../docs/pipeline.md) has a check. A step's output can't feed the next step until its BLOCK items pass.

| Steps | What's checked | Checked against | File |
|---|---|---|---|
| 1 | Brief | The user's prompt and the brand kit | [checks/brief.md](checks/brief.md) BR |
| 2 | Research | Sources, dates, inspiration-only rule | [checks/brief.md](checks/brief.md) RS |
| 3 | Concepts (APPROVAL A) | The brief, research, premise rules | [checks/brief.md](checks/brief.md) CO |
| 4–6 | Synopsis, scenes, hook, timing and lock | The approved concept and the brief | [checks/story.md](checks/story.md) ST, HK |
| 7–9 | Scratch voices, temp sound, voice-only cut (APPROVAL B) | The locked script | [checks/radio-cut.md](checks/radio-cut.md) R |
| 10–13 | Creative parents, boards, style prefix, storyboard (APPROVAL C) | The brief, brand kit, concept, research, the user's references | [checks/look.md](checks/look.md) M, SB |
| 14–17 | Character briefs, wardrobe bible, acting profiles, product bible | The locked script, style prefix and brand kit | [checks/characters-and-product.md](checks/characters-and-product.md) CH, WB, AP, PB |
| 18–20 | Reference images, including the product sheet | Moodboard, master identity sheet, wardrobe bible, product bible | [checks/plates.md](checks/plates.md) S |
| 21–25 | Asset mapping, blocking, shot prompts, performance, costume pass; story order before spend | Script, cue sheet, storyboard, locked plates, locked text, `setups.csv` | [checks/shot-plan.md](checks/shot-plan.md) B, [checks/story-order.md](checks/story-order.md) SO1–SO2 |
| 26 | Brand safety and cost (APPROVAL D) | Brief, brand kit, product bible, disclaimers, things to avoid | [checks/brand-compliance.md](checks/brand-compliance.md) BC |
| 27 | Generated shots, including face match, stray text, colour, story order and beat contract | Blocking, plates, product sheet, style prefix, wardrobe, beat colour targets, `setups.csv` | [checks/shots.md](checks/shots.md) G, [checks/story-order.md](checks/story-order.md) SO3–SO5 |
| 28–29 | Final voices and sound | Cue sheet, locked voice prompts, locked picture | [checks/final-sound.md](checks/final-sound.md) FS |
| 30 | Final cut, captions, end card, exports; colour at every cut; stranger test and arc; brand compliance again | Everything above | [checks/final-cut.md](checks/final-cut.md) F, [checks/story-order.md](checks/story-order.md) SO6–SO8, [checks/brand-compliance.md](checks/brand-compliance.md) BC |
| 31 | Pitch deck | Premise, script, show-vs-protect | [checks/pitch-deck.md](checks/pitch-deck.md) P |
| 32 | Posts | Script, brief, show-vs-protect | [checks/posts.md](checks/posts.md) PO |

### The four approvals

Some gates are the user's call. The harness stops, shows what's being approved, records the decision as a `HUMAN` verdict, and writes it to the decision log ([references/decision-log.md](references/decision-log.md)) with the person as author.

| # | After step | The user approves | Recorded in |
|---|---|---|---|
| A | 3 | One story concept | `concepts.md` (brief-intake) |
| B | 9 | The script, heard as the voice-only cut | [checks/radio-cut.md](checks/radio-cut.md) R8 |
| C | 13 | The moodboard and the storyboard | [checks/look.md](checks/look.md) M8 |
| D | 26 | Brand safety, disclaimers, things to avoid and the credit estimate | [checks/brand-compliance.md](checks/brand-compliance.md) BC14 |

Order and gates: [../../docs/pipeline.md](../../docs/pipeline.md).

## Reads

Every check can read the locked inputs: `brief.md` and the brand kit in `brand/` (brief-intake), `product/product-bible.md` and the product plates (product-lock), `storyboard/` (shotlist-builder), `hook.md` (hook-writer), `style-prefix.md` and the colour board swatches (moodboarding), `script.md` and `line-timing.md` (screenwriter), `cue-sheet.csv` (sound-designer), `plates/register.md` and the locked plates, `wardrobe-bible.md` and `continuity-sheet.md` (costume-designer), acting profiles and voice prompts (acting-director), blocking plans (shotlist-builder).

## Makes

- `films/<film>/checks/verdicts.jsonl` — one record per check item per attempt. Format: [checks/verdict-format.md](checks/verdict-format.md).
- `films/<film>/decision-log.jsonl` — one line per creative decision and lock, with who made it. Format and rules: [references/decision-log.md](references/decision-log.md). A creative decision authored by the harness is a BLOCK at every check.

## Workflow — running a check

1. **Confirm the inputs are locked.** A check against an unlocked reference is meaningless; stop and say which input isn't locked.
2. **Run every item** in the stage's list, using its method:

   | Method | Who runs it |
   |---|---|
   | `CODE` | A script: ffprobe, face embeddings, OCR, string match, Lab colour distance. No model judgment. Ready-made tools are listed under [Tools](#tools). Frame and file commands: [../video-making/references/ffmpeg-recipes.md](../video-making/references/ffmpeg-recipes.md). |
   | `VISION` | A vision model on still images (plates, or frames pulled from clips at 0/25/50/75/100%). It can't judge motion or timing. Ask for strict JSON per item ID, never a free review. |
   | `TEXT` | A language model reading text (prompts, script, shot list, deck). |
   | `HUMAN` | The user decides. The run stops and waits. |

3. **Record a verdict per item** in `verdicts.jsonl`. For every `HUMAN` approval, also append a decision-log line ([references/decision-log.md](references/decision-log.md)); check that the log has no creative decision authored by the harness.
4. **Apply severity.** `BLOCK` — a fail stops the stage. `WARN` — logged and shown, the stage can pass.
5. **Route failures** to the owning skill with the failing IDs and evidence (table below). Never fix the work yourself.
6. **Show the taste notes** relevant to the stage, labelled advisory.

### Fix routing

| Failure in | Goes to |
|---|---|
| Brief, concepts | brief-intake (asks the user only for what's missing) |
| Research | trend-research |
| Synopsis, scenes, timing | screenwriter |
| Hook | hook-writer |
| Character brief / wardrobe / acting profile / product bible | character-developer / costume-designer / acting-director / product-lock |
| Final voices and sound | sound-designer (voice prompt faults: acting-director) |
| Posts | tanrain-repurpose |
| Style prefix or boards | moodboarding — the user says what's off |
| Storyboard | shotlist-builder (breakdown) or lira-image-prompts (frames) |
| Radio cut rhythm | screenwriter (step 5), then sound-designer re-assembles |
| Plate or shot, any fault | **shot-doctor** first: it names the root cause and picks the cheapest repair, then hands it to one of the owners below |
| Plate, local fault | lira-image-prompts fix lane ([../lira-image-prompts/references/fix-lane.md](../lira-image-prompts/references/fix-lane.md)) |
| Plate, global fault (wrong face, wrong look) | Regenerate via character-developer / lira-image-prompts — a rebuild is not an edit |
| Product plate or product in a shot | product-lock (bible facts) and lira-image-prompts (plate prompts and fixes); in a shot, the repair loop |
| Brand compliance | the owner of the failing item: brief-intake (disclaimers, things to avoid, claims), hook-writer (captions, end card), product-lock (product), sound-designer (music licence) |
| Shot plan | shotlist-builder (breakdown, timing, blocking); costume-designer (wardrobe text); acting-director (performance text) |
| Generated shot | shot-doctor ([../shot-doctor/SKILL.md](../shot-doctor/SKILL.md)) → trim (video-making), colour match (colourist), or prompt repair (seedance-2-pro-director repair loop); max 3 attempts, then the user |
| Colour off target or a jump at a cut | colourist |
| Story order (element too early, payoff missing) caused by locked text | the person, via the owner of that locked text |
| Final cut timing / continuity / exports | video-making (assembly, captions burn-in, versions) or back to the shot stage |
| Deck slide | ai-film-pitch-deck — rewrite the failing slide only |

## Tools

Working scripts for the `CODE` checks. Each prints one verdict per target in the [verdict format](checks/verdict-format.md). Tested on the stargazing film (2 Dec 2026), where each caught a real failure.

| Tool | Checks | What it does | Needs |
|---|---|---|---|
| [tools/face_check.py](tools/face_check.py) | S1–S3, G3 | Face similarity of images or clip frames to a master plate | insightface, onnxruntime, opencv-python-headless |
| [tools/text_check.py](tools/text_check.py) | S21, G18 | Finds readable text the shot doesn't allow | rapidocr-onnxruntime |
| [tools/story_order_lint.py](tools/story_order_lint.py) | SO2, B16 | Finds elements named in prompts or locked text before their beat | Python only |
| [../colourist/tools/colour_stats.py](../colourist/tools/colour_stats.py) | G19, F7 | Lab colour vs beat target and across cuts | numpy, pillow, ffmpeg |

```bash
pip install insightface onnxruntime opencv-python-headless rapidocr-onnxruntime numpy pillow
```

## Rules

1. **Check against what's locked, never against taste you invent.** If no locked reference exists for an item, the item is skipped and logged as `skipped`, not passed.
2. **Thresholds marked *(tune)* are starting values.** Calibrate face-similarity and palette thresholds on the first locked plate (and one deliberately wrong face) before trusting them.
3. **Locked text failures are fixed by re-inserting the locked text, never by rewording it.**
4. **Vision on stills is a weak signal for motion and acting.** Anything about movement or performance is `WARN` from stills; the user reviews flagged shots in motion.
5. **Skill self-checks are not gates.** Other skills keep their own pre-send checklists (e.g. seedance-2-pro-director's QA list, acting-director's pre-send list). These checks run after, at the hand-off. They may cite those lists but don't repeat them.
6. **Taste notes are Tan's and advisory.** Show them; never fail work for ignoring them. Cite the review each one came from.

## References

| File | What's in it | Read when |
|---|---|---|
| [checks/](checks/) | One pass/fail list per gate, including [brand-compliance.md](checks/brand-compliance.md) | Running a gate |
| [checks/verdict-format.md](checks/verdict-format.md) | The JSON record every check item returns | Writing or reading verdicts |
| [references/decision-log.md](references/decision-log.md) | The record of every creative decision and who made it; the rule that the AI never decides | Every approval and every lock |
| [references/taste-notes.md](references/taste-notes.md) | Tan's directorial instincts from her own reviews (blocking, colour, pacing, sound) | Directing, shot planning, editing, writing prompts; shown beside checks |
