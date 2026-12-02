# Repo map

Every file in the repo and what it is. Generated from the files themselves.

## Top level

| File | What it is |
|---|---|
| [`README.md`](../README.md) | Start here: what the repo is and where to look |
| [`CLAUDE.md`](../CLAUDE.md) | Project context for Claude Code: who, what we're building, how |
| [`docs/README.md`](README.md) | Index of the docs, in reading order |
| `backend/` | The harness server (FastAPI): `config.py` (settings; secrets never leave it), `app.py` (API), `tests/` |
| `frontend/` | The React app (Vite, TypeScript, Tailwind): `src/api/client.ts` (typed API client), `src/App.tsx` |
| [`fixtures/`](../fixtures/README.md) | The recorded test run, small, for replay mode |
| `Makefile`, `.env.example`, `.github/workflows/ci.yml` | Setup, run and test commands; settings template; CI |
| [`docs/one-pager.md`](one-pager.md) | The idea in one page |
| [`docs/brand-experience.md`](brand-experience.md) | What the brand sees: the input form with every option and default, the four approval screens, cost at every stage, changes after approval, music sources |
| [`docs/pipeline.md`](pipeline.md) | The 32 steps: skill, tool, output, approval and gate for each; modes; artifact folder; who owns what |
| [`docs/prd.md`](prd.md) | Product requirements, in sync with the repo |
| [`docs/lld.md`](lld.md) | Low-level design: components, data, interfaces, cost, API, UI, decisions closed |
| [`docs/pricing.md`](pricing.md) | Credits used + 10% |
| [`docs/build-plan.md`](build-plan.md) | How the code gets written: milestones M0–M8, what each delivers, done-when tests, keys needed |
| [`docs/decisions.md`](decisions.md) | Why it is structured this way |
| [`docs/test-run.md`](test-run.md) | The end-to-end pipeline test: what was tested, spend, failures and fixes, check results, lessons |
| [`docs/repo-map.md`](repo-map.md) | This file |
| [`skills/README.md`](../skills/README.md) | The 22 skills by stage, modes, and who hands what to whom |

## `brief-intake` — steps 1, 3, 26

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/brief-intake/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/brief-template.md`](../skills/brief-intake/references/brief-template.md) | Brief template |
| [`references/concepts.md`](../skills/brief-intake/references/concepts.md) | Building concept options (step 3) |
| [`references/questions.md`](../skills/brief-intake/references/questions.md) | The minimum questions |
| [`references/safety-and-cost.md`](../skills/brief-intake/references/safety-and-cost.md) | Brand safety and cost (step 26) |

## `trend-research` — steps 2

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/trend-research/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/hook-library.md`](../skills/trend-research/references/hook-library.md) | Hook library |
| [`references/reference-library.md`](../skills/trend-research/references/reference-library.md) | Reference library |
| [`references/sources.md`](../skills/trend-research/references/sources.md) | Sources |

## `prompt-foundations` — steps 13–27

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/prompt-foundations/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/locked-text.md`](../skills/prompt-foundations/references/locked-text.md) | Locked text |
| [`references/universal-rules.md`](../skills/prompt-foundations/references/universal-rules.md) | Universal prompt rules |

## `tool-stack` — all steps

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/tool-stack/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/audio-and-sources.md`](../skills/tool-stack/references/audio-and-sources.md) | Audio tools and reference sources |
| [`references/edit-models.md`](../skills/tool-stack/references/edit-models.md) | Edit and variation models |
| [`references/image-models.md`](../skills/tool-stack/references/image-models.md) | Image generation models (Higgsfield) |
| [`references/research-tools.md`](../skills/tool-stack/references/research-tools.md) | Research tools and reference sources |
| [`references/video-models.md`](../skills/tool-stack/references/video-models.md) | Video generation models |

## `director-eye` — every check

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/director-eye/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`checks/brand-compliance.md`](../skills/director-eye/checks/brand-compliance.md) | Check — Brand compliance |
| [`checks/brief.md`](../skills/director-eye/checks/brief.md) | Check — Brief, research and concepts |
| [`checks/characters-and-product.md`](../skills/director-eye/checks/characters-and-product.md) | Check — Characters, wardrobe, acting and product |
| [`checks/final-cut.md`](../skills/director-eye/checks/final-cut.md) | Check — Final cut (humanize) |
| [`checks/final-sound.md`](../skills/director-eye/checks/final-sound.md) | Check — Final voices and sound |
| [`checks/look.md`](../skills/director-eye/checks/look.md) | Check — Look and storyboard |
| [`checks/pitch-deck.md`](../skills/director-eye/checks/pitch-deck.md) | Check — Pitch deck |
| [`checks/plates.md`](../skills/director-eye/checks/plates.md) | Check — Plates (character, location, prop) |
| [`checks/posts.md`](../skills/director-eye/checks/posts.md) | Check — Posts |
| [`checks/radio-cut.md`](../skills/director-eye/checks/radio-cut.md) | Check — Radio cut (listen with eyes closed) |
| [`checks/shot-plan.md`](../skills/director-eye/checks/shot-plan.md) | Check — Shot plan (breakdown, blocking, prompts) |
| [`checks/shots.md`](../skills/director-eye/checks/shots.md) | Check — Generated shots |
| [`checks/story.md`](../skills/director-eye/checks/story.md) | Check — Story, hook and script lock |
| [`checks/story-order.md`](../skills/director-eye/checks/story-order.md) | Check — Story order and clarity: setups register, no element before its beat, beat contract, stranger test, arc |
| [`checks/verdict-format.md`](../skills/director-eye/checks/verdict-format.md) | Verdict format |
| [`references/decision-log.md`](../skills/director-eye/references/decision-log.md) | Decision log |
| [`references/taste-notes.md`](../skills/director-eye/references/taste-notes.md) | Taste notes — Tan's directorial instincts |
| [`tools/face_check.py`](../skills/director-eye/tools/face_check.py) | Face match to the master plate (S1, G3), calibrated |
| [`tools/text_check.py`](../skills/director-eye/tools/text_check.py) | Stray-text detector (S21, G18) |
| [`tools/story_order_lint.py`](../skills/director-eye/tools/story_order_lint.py) | Story-order lint for prompts and locked text (SO2, B16) |

## `screenwriter` — steps 4–6

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/screenwriter/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/story-frameworks.md`](../skills/screenwriter/references/story-frameworks.md) | Story frameworks |
| [`references/style-rules.md`](../skills/screenwriter/references/style-rules.md) | Style rules |
| [`references/timing-and-cutting.md`](../skills/screenwriter/references/timing-and-cutting.md) | Screen time and cutting |
| [`references/workflow.md`](../skills/screenwriter/references/workflow.md) | Workflow |
| [`templates/beat-outline.md`](../skills/screenwriter/templates/beat-outline.md) | Beat outline — <film> |
| [`templates/character-bible.md`](../skills/screenwriter/templates/character-bible.md) | Character bible — <film> |
| [`templates/synopsis.md`](../skills/screenwriter/templates/synopsis.md) | Synopsis — <film> |
| [`templates/worldbuilding.md`](../skills/screenwriter/templates/worldbuilding.md) | World and mythology — <film> |
| [`tools/build_bilingual.js`](../skills/screenwriter/tools/build_bilingual.js) | Bilingual screenplay -> .docx |
| [`tools/build_screenplay.js`](../skills/screenwriter/tools/build_screenplay.js) | Hollywood-format screenplay -> .docx |
| [`tools/build_treatment.js`](../skills/screenwriter/tools/build_treatment.js) | Beat outline (treatment) -> .docx |

## `hook-writer` — steps 5, 30

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/hook-writer/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/captions-and-end-card.md`](../skills/hook-writer/references/captions-and-end-card.md) | Captions, end card and disclaimers (step 30) |
| [`references/hooks.md`](../skills/hook-writer/references/hooks.md) | Hooks (step 5) |

## `sound-designer` — steps 7–9, 28–29

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/sound-designer/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/final-sound-pass.md`](../skills/sound-designer/references/final-sound-pass.md) | Final sound pass (step 29) |
| [`references/radio-cut.md`](../skills/sound-designer/references/radio-cut.md) | Radio cut and cue sheet (steps 8 and 9) |
| [`references/voice-production.md`](../skills/sound-designer/references/voice-production.md) | Voice production (steps 7 and 28) |

## `moodboarding` — steps 10–12

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/moodboarding/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/handoff-and-style-prefix.md`](../skills/moodboarding/references/handoff-and-style-prefix.md) | Handoff document and style prefix (step 12) |
| [`references/phases.md`](../skills/moodboarding/references/phases.md) | Moodboarding phases |
| [`references/study-material.md`](../skills/moodboarding/references/study-material.md) | Study material (craft vocabulary only) |

## `my-design-taste` — steps 11

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/my-design-taste/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |

## `character-developer` — steps 14, 18–19

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/character-developer/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/arc.md`](../skills/character-developer/references/arc.md) | Part 1 — The arc (step 14) |
| [`references/sheet-templates.md`](../skills/character-developer/references/sheet-templates.md) | Sheet templates |
| [`references/sheets.md`](../skills/character-developer/references/sheets.md) | Part 2 — The sheets (steps 18–19) |

## `costume-designer` — steps 15, 25

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/costume-designer/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/fabric-behavior.md`](../skills/costume-designer/references/fabric-behavior.md) | Fabric Behavior — prompt vocabulary per fiber |
| [`references/indian-textiles.md`](../skills/costume-designer/references/indian-textiles.md) | Indian & Odia Textiles — accuracy reference |
| [`references/wardrobe-bible-format.md`](../skills/costume-designer/references/wardrobe-bible-format.md) | Wardrobe bible and continuity formats |

## `acting-director` — steps 16, 24

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/acting-director/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/craft.md`](../skills/acting-director/references/craft.md) | The craft: what good acting is |
| [`references/master-profile-and-voice.md`](../skills/acting-director/references/master-profile-and-voice.md) | Master profile and voice prompt (step 16) |
| [`references/physical-cues.md`](../skills/acting-director/references/physical-cues.md) | Physical cues — how a beat shows on the body |
| [`references/quality-control.md`](../skills/acting-director/references/quality-control.md) | Quality control |
| [`references/scene-adaptation.md`](../skills/acting-director/references/scene-adaptation.md) | Scene adaptation — the performance layer of each shot (step 24) |
| [`references/worked-example.md`](../skills/acting-director/references/worked-example.md) | Worked example (invented character — use as a pattern, not as content) |

## `product-lock` — steps 17, 20

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/product-lock/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/product-bible.md`](../skills/product-lock/references/product-bible.md) | Product bible |
| [`references/product-sheet.md`](../skills/product-lock/references/product-sheet.md) | Product reference sheet |

## `lira-image-prompts` — steps 13, 18–20

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/lira-image-prompts/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/anti-fail-rules.md`](../skills/lira-image-prompts/references/anti-fail-rules.md) | Image anti-fail rules |
| [`references/building-blocks.md`](../skills/lira-image-prompts/references/building-blocks.md) | Building blocks |
| [`references/fix-lane.md`](../skills/lira-image-prompts/references/fix-lane.md) | Fix lane and variations |
| [`references/location-and-prop-templates.md`](../skills/lira-image-prompts/references/location-and-prop-templates.md) | Location and prop templates |

## `shotlist-builder` — steps 13, 21–23

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/shotlist-builder/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/plan-types.md`](../skills/shotlist-builder/references/plan-types.md) | Plan types |
| [`references/prompt-density.md`](../skills/shotlist-builder/references/prompt-density.md) | Prompt density |
| [`references/spatial-blocking.md`](../skills/shotlist-builder/references/spatial-blocking.md) | Spatial blocking (top-down plan) |
| [`references/storyboard.md`](../skills/shotlist-builder/references/storyboard.md) | Storyboard (step 13) |
| [`templates/html-template.md`](../skills/shotlist-builder/templates/html-template.md) | HTML template |

## `seedance-2-pro-director` — steps 23, 27

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/seedance-2-pro-director/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/camera-emotion.md`](../skills/seedance-2-pro-director/references/camera-emotion.md) | Camera–emotion sync |
| [`references/chinese-prompt-patterns.md`](../skills/seedance-2-pro-director/references/chinese-prompt-patterns.md) | Chinese prompt patterns (提示词) |
| [`references/english-prompt-structure.md`](../skills/seedance-2-pro-director/references/english-prompt-structure.md) | English prompt structure |
| [`references/establishing-shots.md`](../skills/seedance-2-pro-director/references/establishing-shots.md) | Establishing shots (Higgsfield Cinema Studio) |
| [`references/repair-loop.md`](../skills/seedance-2-pro-director/references/repair-loop.md) | Repair loop |
| [`references/style-block.md`](../skills/seedance-2-pro-director/references/style-block.md) | Style block |
| [`references/text-and-audio.md`](../skills/seedance-2-pro-director/references/text-and-audio.md) | Text and audio layers |

## `video-making` — steps 30

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/video-making/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/ffmpeg-recipes.md`](../skills/video-making/references/ffmpeg-recipes.md) | ffmpeg recipes |

## `shot-doctor` — steps 18–20, 27 (after a failed check)

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/shot-doctor/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/failure-taxonomy.md`](../skills/shot-doctor/references/failure-taxonomy.md) | Failure classes, repair ladder, class → first repair |
| [`references/repair-library.md`](../skills/shot-doctor/references/repair-library.md) | Repairs that worked, from real runs |

## `colourist` — steps 13, 27, 30

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/colourist/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/colour-targets.md`](../skills/colourist/references/colour-targets.md) | Lab targets per beat, thresholds, matching, film-wide pass |
| [`tools/colour_stats.py`](../skills/colourist/tools/colour_stats.py) | Colour vs beat target and across cuts (G19, F7) |
| [`tools/colour_match.py`](../skills/colourist/tools/colour_match.py) | Per-shot matching LUT (.cube) |

## `ai-film-pitch-deck` — steps 31

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/ai-film-pitch-deck/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
| [`references/deck-architecture.md`](../skills/ai-film-pitch-deck/references/deck-architecture.md) | Deck architecture |
| [`references/producer-sections.md`](../skills/ai-film-pitch-deck/references/producer-sections.md) | Producer sections |
| [`references/show-vs-protect.md`](../skills/ai-film-pitch-deck/references/show-vs-protect.md) | Show vs protect |

## `tanrain-repurpose` — steps 32

| File | Contents |
|---|---|
| [`SKILL.md`](../skills/tanrain-repurpose/SKILL.md) | Entry point: role, steps, inputs, outputs, workflow, rules |
