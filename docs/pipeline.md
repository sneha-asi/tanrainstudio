# Pipeline

How an AI film is made, step by step. Length is set in `brief.md`; **brand films are currently up to 60 seconds**. For each step: which skill runs each step, which tool it uses, what it produces, and where it stops for a check or an approval. This is the single source of truth for the order of work; skills link here instead of restating it.

**Legend.** *Skill* = a Claude skill in `skills/`. *Tool* = the outside platform (details in `skills/tool-stack`). *Makes* = the file the step produces (paths in [Artifacts](#artifacts)).
**CHECK** = a director-eye check. **Every step has one**; the full step-to-check map is in [`director-eye`](../skills/director-eye/SKILL.md#pipeline-checks). **APPROVAL** = the user decides. **GATE** = nothing downstream starts until it passes.

## Modes

**The AI never decides; the person always chooses.** Every choice is written to `decision-log.jsonl` with the person as its author ([format](../skills/director-eye/references/decision-log.md)).

| Mode | Used for | Behaviour |
|---|---|---|
| **Assisted** (default) | Creative steps for brands and anyone starting from a simple prompt | The skill drafts 2–3 options from the brief, brand kit and research; the person picks or edits; nothing locks until they approve |
| **Socratic** | Creative steps for directors who want full authorship | The skill only asks questions and never supplies the creative answer |
| **Automated** | Craft steps with known rules (sheets, prompts, checks, assembly) | Runs on its own from locked inputs, always followed by a check |

The creative mode (Assisted or Socratic) is set in `brief.md`; every creative skill reads it.

## Optional deliverables

Set in `brief.md` under `deliverables`. On by default for brand films; the user can switch any off, and their checks are then skipped, not failed.

| Deliverable | Skill |
|---|---|
| Hook for the first 2–3 seconds | hook-writer |
| Burned-in captions | hook-writer, video-making |
| End card with logo and call to action | hook-writer, video-making |
| Extra aspect ratios (9:16, 1:1, 4:5) | video-making |

## The four approvals

| # | After step | The user approves |
|---|---|---|
| A | 3 | One story concept (emotion, story, hook) |
| B | 9 | The script, heard as the voice-only cut |
| C | 13 | The moodboard and the storyboard |
| D | 26 | Brand safety, disclaimers, things to avoid, and the credit estimate, then generation starts |

The brand sees these as four stops: **story** (A and B), **moodboard** and **storyboard** (C, shown one after the other) and **cost** (D). Screens, the input form and every option: [`brand-experience.md`](brand-experience.md).

## 0. Brief

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 1 | Brief intake: turn a simple prompt plus the brand kit into a full brief. Ask only what's missing. | brief-intake | — | `brief.md`, `brand/` |
| 2 | Research: what's trending, hooks that are working, visual references for the category. | trend-research | Firecrawl, Pinterest, Cosmos, platform trend pages | `research/` |
| 3 | Concept options: 2–3 concepts (Assisted) or questions until the person writes their own (Socratic); each has an emotional premise, a story and a hook idea. | brief-intake (premise rules from moodboarding) | — | `concepts.md`, `premise.md` |

**CHECK — brief, research, concepts** (`director-eye/checks/brief.md`). **APPROVAL A — concept.**

## 1. Story

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 4 | Synopsis: logline, controlling idea, story framework, setups and payoffs (also as `setups.csv` for the story-order checks). | screenwriter | Claude | `synopsis.md`, `setups.csv` |
| 5 | Beat outline, then scenes; the hook for the first 2–3 seconds (if requested). Every scene audited for value change. | screenwriter + hook-writer | Claude | `beat-outline.md`, `script.md`, `hook.md` |
| 6 | Timing and lock: estimate screen time, fit the target length from `brief.md` (brand films: up to 60 s), export. | screenwriter | Claude | `script.docx`, `line-timing.md` |

**CHECK — story, hook and lock** (`director-eye/checks/story.md`).

## 2. Timing (voice-only cut)

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 7 | Scratch voice for every line, timed from `line-timing.md`. | sound-designer | ElevenLabs | `audio/scratch/` |
| 8 | Temp music, SFX, ambience. | sound-designer | Licensed music libraries | `audio/temp/` |
| 9 | Assemble the voice-only cut; write the cue sheet. | sound-designer | ffmpeg | `radio-cut.wav`, `cue-sheet.csv` |

**CHECK — radio cut** (`director-eye/checks/radio-cut.md`). **APPROVAL B — script.**
**GATE — script and cue sheet locked.** The cue sheet now fixes every shot's length.

## 3. Look

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 10 | Three creative parents (emotional, visual, atmosphere). | moodboarding | — | `handoff.md` |
| 11 | The boards: character, world, symbol, camera, colour, built from research and the brand kit. | moodboarding (+ my-design-taste for Tan's own work) | Pinterest, Cosmos | `boards/` |
| 12 | Master board, handoff document, style prefix. | moodboarding | — | `master-board.png`, `handoff.md`, `style-prefix.md` |
| 13 | Storyboard: shot breakdown timed to the cue sheet, one still frame per shot. | shotlist-builder + lira-image-prompts | Soul Cinema | `storyboard/` |

**CHECK — look** (`director-eye/checks/look.md`). **APPROVAL C — moodboard and storyboard.** After approval, colourist measures each approved storyboard frame as that beat's colour target (`grade/targets.json`).

## 4. Characters and product

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 14 | Character arc: want, need, cost on the body. | character-developer | — | `characters/<name>/brief.md` |
| 15 | Wardrobe bible: locked phrases, continuity sheet. | costume-designer | — | `wardrobe-bible.md`, `continuity-sheet.md` |
| 16 | Acting profile and locked voice prompt per character. | acting-director | — | `characters/<name>/acting-profile.md` |
| 17 | Product lock: the product's exact shape, label, colours and logo as locked text and a reference sheet spec. | product-lock | — | `product/product-bible.md` |

**CHECK — characters, wardrobe, acting, product** (`director-eye/checks/characters-and-product.md`).

## 5. Reference images (plates)

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 18 | Master identity sheet per character. | character-developer + lira-image-prompts | Soul 2.0 (other views as Kling edits of the master) | `plates/characters/<name>/master.png` |
| 19 | Outfits, accessories, states, faceless anchor. | character-developer + lira-image-prompts | Kling Image 4.0 edits of the master | `plates/characters/<name>/…` |
| 20 | Locations, props and the product sheet. | lira-image-prompts (+ product-lock for the product) | Locations: Soul Cinema. Props and product: Kling Image 4.0 edit | `plates/locations/`, `plates/props/`, `plates/product/` |

**CHECK — plates** (`director-eye/checks/plates.md`). Failures go to shot-doctor, which picks the repair (usually the fix lane).
**GATE — every plate `locked` in `plates/register.md`.** No video before this.

## 6. Shots

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 21 | Map every locked plate to its shots. | shotlist-builder | — | `shotlist/assets.md` |
| 22 | Blocking: top-down plan per scene. | shotlist-builder | — | `shotlist/blocking/<scene>.svg` |
| 23 | Shot prompts, grouped and timed to the cue sheet. | shotlist-builder + seedance-2-pro-director | — | `shotlist/shotlist.html` |
| 24 | Performance layer per character per shot. | acting-director | — | (inside each prompt) |
| 25 | Costume pass. | costume-designer | — | `shotlist/costume-pass.md` |
| 26 | Brand safety and cost: compliance check, user's disclaimers and things to avoid, credit estimate. | director-eye + brief-intake | — | `safety.md`, `cost-estimate.md` |

**CHECK — shot plan, story order and brand compliance** (`director-eye/checks/shot-plan.md`, `story-order.md` SO1–SO2, `brand-compliance.md`). **APPROVAL D — go.**

## 7. Generate

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 27 | Generate every shot with its locked plates as references. | seedance-2-pro-director | Seedance 2.0 (every shot in v1; Cinema Studio for establishing shots once tested) | `clips/<shot>_a<n>.mp4` |

**CHECK — shots** (`director-eye/checks/shots.md`, `story-order.md` SO3–SO5). Fail → shot-doctor picks the cheapest repair (trim, colour match, reference swap, prompt repair, split), max 3 attempts, then the user.

## 8. Finish

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 28 | Final voices from the locked voice prompts. | sound-designer | ElevenLabs | `audio/final/voices/` |
| 29 | Final sound: music, SFX, ambience against picture. | sound-designer | DAW | `audio/final/mix.wav` |

**CHECK — final voices and sound** (`director-eye/checks/final-sound.md`).

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 30 | Match colour shot to shot (colourist), assemble to the cue sheet; then, if requested, captions, end card with logo and call to action, and one export per extra aspect ratio. | colourist + video-making + hook-writer | ffmpeg | `final/` |

**CHECK — final cut, story clarity and brand compliance** (`director-eye/checks/final-cut.md`, `story-order.md` SO6–SO8, `brand-compliance.md`).

## 9. Release (optional)

| # | Step | Skill | Tool | Makes |
|---|---|---|---|---|
| 31 | Pitch deck. | ai-film-pitch-deck | PowerPoint | `release/deck.pptx` |
| 32 | Posts in Tan's voice. | tanrain-repurpose | — | `release/posts/` |

**CHECK — deck and posts** (`director-eye/checks/pitch-deck.md`, `posts.md`).

---

## Artifacts

One folder per film. Every skill reads and writes these paths, so the harness always knows what exists and what's locked.

```
films/<film>/
├── brief.md                       1   brief-intake   (mode, length, aspect ratios, platform, CTA, deliverables)
├── brand/                         1   brief-intake   brand kit as given: logo, colours, fonts, tone, rules
├── research/                      2   trend-research trends, hooks, references (inspiration only)
├── concepts.md                    3   brief-intake   2–3 options; the approved one is marked
├── premise.md                     3   brief-intake
├── synopsis.md                    4   screenwriter
├── beat-outline.md                5   screenwriter
├── character-bible.md             4–5 screenwriter
├── script.md / script.docx        6   screenwriter   — LOCKED
├── hook.md                        5   hook-writer    hook, captions, end card copy
├── line-timing.md                 6   screenwriter
├── audio/  scratch/ temp/ final/  7, 8, 28–29 sound-designer
├── radio-cut.wav, cue-sheet.csv   9   sound-designer — LOCKED
├── boards/, master-board.png      11–12 moodboarding
├── handoff.md                     10–12 moodboarding
├── style-prefix.md                12  moodboarding   — LOCKED text
├── storyboard/                    13  shotlist-builder
├── characters/<name>/brief.md     14  character-developer
├── characters/<name>/acting-profile.md 16 acting-director (voice prompt = LOCKED text)
├── wardrobe-bible.md              15  costume-designer (locked phrases = LOCKED text)
├── continuity-sheet.md            15  costume-designer
├── product/product-bible.md       17  product-lock   (product phrase = LOCKED text)
├── plates/register.md             18–20 status of every plate: candidate / locked
├── plates/ characters/ locations/ props/ product/
├── shotlist/ assets.md blocking/ shotlist.html costume-pass.md   21–25
├── safety.md, cost-estimate.md    26  director-eye + brief-intake
├── setups.csv                     4   screenwriter   setups and payoffs with intro beats (story-order checks)
├── clips/                         27  seedance-2-pro-director
├── checks/repairs.jsonl           18–20, 27 shot-doctor  every repair: class, rung, cost, outcome
├── grade/                         13, 27, 30 colourist  targets.json, per-shot .cube LUTs, matched clips
├── checks/verdicts.jsonl          every CHECK  director-eye
├── decision-log.jsonl             every creative decision and lock, authored by the person
├── credits.jsonl                  every generation: credits used (for billing)
├── final/                         30  video-making
└── release/                       31–32
```

## Who owns what

Each kind of knowledge lives in exactly one skill. Others link to it.

| Knowledge | Owner |
|---|---|
| Turning a simple prompt and brand kit into a brief; concept options; disclaimers and things to avoid | `brief-intake` |
| Trends, working hooks, reference collection from the web | `trend-research` |
| Hooks, captions, end card and call to action | `hook-writer` |
| The product as a locked asset | `product-lock` |
| Which tool for which job; every model's limits and parameters | `tool-stack` |
| Rules every prompt follows; locked text and prompt assembly order | `prompt-foundations` |
| Story structure, scenes, screen-time maths, script export | `screenwriter` |
| The look, the boards, the style prefix | `moodboarding` (+ `my-design-taste`) |
| Arc, want vs need; what sheets each character needs | `character-developer` |
| Clothes, fabric, period and textile accuracy, locked garment phrases | `costume-designer` |
| Performance, physical cues, voice identity | `acting-director` |
| Image prompt craft, location and prop templates, the fix lane | `lira-image-prompts` |
| Shot breakdown, storyboard, blocking, timing to the cue sheet, the HTML shotlist | `shotlist-builder` |
| Video prompt craft (EN and ZH), camera, repair loop | `seedance-2-pro-director` |
| Why an asset failed, which repair to use, attempts and budget, the repair library | `shot-doctor` |
| Colour targets, shot-to-shot colour matching, film-wide look and grain | `colourist` |
| Voices, temp and final sound, voice-only cut, cue sheet | `sound-designer` |
| ffmpeg: conform, join, captions, versions, frame extraction | `video-making` |
| Every pass/fail check, including brand compliance and story order; check tools; Tan's taste notes | `director-eye` |
| The pitch deck | `ai-film-pitch-deck` |
| Posts in Tan's voice | `tanrain-repurpose` |

## Pricing

Billed on credits: **credits used + 10%**. See [`pricing.md`](pricing.md).
