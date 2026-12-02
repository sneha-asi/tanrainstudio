# Skills

22 skills, grouped by pipeline stage. Step numbers refer to [`../docs/pipeline.md`](../docs/pipeline.md).

## Foundations (used by every stage)

| Skill | Owns | Steps |
|---|---|---|
| [`prompt-foundations`](prompt-foundations/) | Rules every prompt follows; locked text; prompt assembly order | 13–27 |
| [`tool-stack`](tool-stack/) | Which tool for which job; model limits, parameters, modes; credit logging | all |
| [`director-eye`](director-eye/) | Every pass/fail check, including brand compliance and story order; working check tools; Tan's taste notes | every CHECK |
| [`shot-doctor`](shot-doctor/) | Why a plate or shot failed, the cheapest repair that can fix it, who does it; attempts, budget, repair library | 18–20, 27 (after a failed check) |

## By stage

| Stage | Skill | Owns | Steps |
|---|---|---|---|
| Brief | [`brief-intake`](brief-intake/) | Simple prompt + brand kit → brief; 2–3 concept options; disclaimers, things to avoid, cost estimate | 1, 3, 26 |
| Brief | [`trend-research`](trend-research/) | Trends, working hooks and visual references from the web | 2 |
| Story | [`screenwriter`](screenwriter/) | Synopsis, beat outline, scenes, screen-time maths, script export | 4, 5, 6 (timing for 7) |
| Story | [`hook-writer`](hook-writer/) | The first 2–3 seconds, captions, end card and call to action | 5, 30 |
| Timing | [`sound-designer`](sound-designer/) | Scratch and final voices, temp sound, voice-only cut, cue sheet, final sound | 7, 8, 9, 28, 29 |
| Look | [`moodboarding`](moodboarding/) | Creative parents, boards, master board, handoff, style prefix; premise rules | 10, 11, 12 |
| Look | [`my-design-taste`](my-design-taste/) | Tan's personal palette, textures, motifs *(optional, not in harness v1: Tan adds her board when she wants)* | 11 |
| Characters | [`character-developer`](character-developer/) | Arc; which sheets each character needs and their prompts | 14, 18, 19 |
| Characters | [`costume-designer`](costume-designer/) | Wardrobe bible, locked garment phrases, continuity, costume pass | 15, 25 |
| Characters | [`acting-director`](acting-director/) | Acting profile, voice prompt, per-shot performance | 16, 24 (voice for 28) |
| Product | [`product-lock`](product-lock/) | The product as a locked asset: product bible, locked phrase, product sheet | 17, 20 |
| Plates | [`lira-image-prompts`](lira-image-prompts/) | Image prompt craft, location and prop templates, storyboard stills, fix lane | 13, 18, 19, 20 |
| Shots | [`shotlist-builder`](shotlist-builder/) | Shot breakdown, storyboard, asset mapping, blocking, HTML shotlist | 13, 21, 22, 23 |
| Shots / Generate | [`seedance-2-pro-director`](seedance-2-pro-director/) | Video prompt craft (EN and ZH), camera, establishing shots, repair loop | 23, 27 |
| Generate / Finish | [`colourist`](colourist/) | Colour targets per beat, shot-to-cut colour measurement, matching LUTs, film-wide look and grain | 13, 27, 30 |
| Finish | [`video-making`](video-making/) | ffmpeg: conform, join, captions, end card, aspect and length versions, frames for checks | 30 |
| Release | [`ai-film-pitch-deck`](ai-film-pitch-deck/) | Pitch deck that shows rigour, never method | 31 |
| Release | [`tanrain-repurpose`](tanrain-repurpose/) | Posts in Tan's voice *(optional, not in harness v1: Tan adds her samples when she wants)* | 32 |

## Modes

**The AI never decides; the person always chooses** (every choice logged, [details](../docs/pipeline.md#modes)).
- **Assisted** (default): creative skills draft 2–3 options; the person picks or edits.
- **Socratic**: creative skills only ask; the person writes every answer.
- **Automated**: craft steps run on locked inputs, always followed by a check.

## How a skill folder is laid out

```
<skill>/
├── SKILL.md        Role → Pipeline steps → Reads → Makes → Workflow → Rules → References
├── references/     detail, read when the workflow points to it
├── templates/      fill-in documents (where the skill produces one)
├── tools/          scripts (screenwriter's .docx builders)
└── checks/         director-eye only: one check list per stage
```

## Who hands what to whom

```
brief-intake ──brief, brand kit, concepts──▶ every skill
trend-research ──hooks, references─────────▶ brief-intake, hook-writer, moodboarding
screenwriter + hook-writer ──script, hook──▶ sound-designer ──cue-sheet.csv──▶ shotlist-builder, video-making
moodboarding ──style-prefix.md────────────▶ lira-image-prompts, seedance-2-pro-director
shotlist-builder + lira ──storyboard───────▶ user (approval C)
character-developer ──brief.md────────────▶ costume-designer, acting-director
costume-designer, product-lock ──locked phrases──▶ plates and every shot prompt
acting-director ──voice prompt────────────▶ sound-designer (final voices), seedance-2-pro-director
plates ──▶ shotlist-builder ──prompts──▶ seedance-2-pro-director ──clips──▶ video-making (+ hook-writer captions, end card)
every stage ──outputs──▶ director-eye ──verdicts──▶ next stage, or shot-doctor ──cheapest repair──▶ owner skill (trim, colourist, fix lane, repair loop) or the person
colourist ──matched clips──▶ video-making
```
