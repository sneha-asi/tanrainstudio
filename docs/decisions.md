# Decisions

Why the skills are structured the way they are. Newest first. Nothing here is open: every question has a decision.

## MVP decisions (2 Dec 2026)

| Decision | Where it lives |
|---|---|
| The harness's thinking runs on the OpenAI API by default, behind a provider interface; Anthropic is a config switch. Switching means re-running the recorded test case first | `docs/lld.md` §8.1 |
| Frontend: React + TypeScript + Vite + Tailwind; backend: Python FastAPI | `docs/lld.md` §3 |
| MVP has no storage service of its own: images made in the pipeline are passed to Higgsfield by their own Higgsfield links; the brand's own images go through Higgsfield's file upload. Everything is downloaded to the film folder at once, and the film's jobs are deleted from Higgsfield when the film is delivered. Private storage comes after the MVP | `docs/lld.md` §8.3 |
| Music: ElevenLabs Music first; if the plan refuses, the harness suggests 3 licensed free tracks (Pixabay Music first) and the brand picks | `docs/lld.md` §8.4 |
| Website reading: our own reader by default, Firecrawl when a key is set | `docs/lld.md` §8.4 |
| v1 makes every shot with Seedance 2.0 (tested). Cinema Studio (establishing shots) and AI Cast (character sheets) join as routing options once they pass the build's smoke test (milestones M4, M6) | `tool-stack`, `docs/build-plan.md` |
| Code is written milestone by milestone, replay first | `docs/build-plan.md` |

## Brand experience (2 Dec 2026)

| Decision | Where it lives |
|---|---|
| The brand sees one form, four stops and the film. Two fields are required (the one-liner and the brand kit or website); everything else is optional with a default | `docs/brand-experience.md` |
| The four brand stops are story, moodboard, storyboard, cost. Moodboard and storyboard are approval C shown as two screens | `docs/pipeline.md`, `docs/brand-experience.md` |
| Every extra is a switch: hook, captions, disclaimer (text and placement), end card, watermark, music, voice, cut-downs, extra formats | `brief-intake` brief template |
| Cost is shown as a range from the form onward and narrows at each stop; every change shows its cost before it runs | `docs/brand-experience.md` |
| Music for brand films: ElevenLabs Music by default, Pixabay Music as a free fallback, the brand's own track if supplied. YouTube music only for private timing (cleared for YouTube only; brand films are commercial) | `tool-stack/references/audio-and-sources.md` |

## Functional depth: repair, colour, story checks (2 Dec 2026)

Added after the first end-to-end test film (stargazing), built from what actually failed in it.

| Decision | Where it lives |
|---|---|
| A failed check goes to **shot-doctor** first: it names the root cause and picks the cheapest repair that can work (trim → colour match → image edit → reference swap → prompt repair → split → ask). The repair library grows with every film | `shot-doctor` |
| **colourist** sets a colour target per beat from the approved storyboard and matches every shot to it with a LUT before assembly; the creative grade stays with the person | `colourist` |
| **Story-order checks**: a setups register (`setups.csv`), no element named or seen before its beat, a beat contract, a stranger test and an emotional-arc check | `director-eye/checks/story-order.md` |
| Measurable checks ship as working tools, calibrated on real output: face match, stray text, story-order lint, colour | `director-eye/tools/`, `colourist/tools/` |
| G3 face match uses the median over frames plus a floor, not the single worst frame: dark, side-on frames of the right person score 0.30–0.45 | `director-eye/checks/shots.md` |
| Balance check before every batch (G0) | `director-eye/checks/shots.md`, `docs/lld.md` §10 |

**Style prefix rule (decided):** the style prefix describes the film's light and look without naming story objects (the stargazing prefix named the fairy lights, which leaked into earlier shots). Story objects and their light go in the shot prompts of the beats where they exist. Check M11 enforces it.

## AI filmmaking and modes (1 Dec 2026)

| Decision | Where it lives |
|---|---|
| The product is **AI filmmaking**; what it makes is a **film**. "Video" is used only for the technology (video models, video generation). Working folders are `films/<film>/`; the pitch skill is `ai-film-pitch-deck` | everywhere |
| Brand films are currently up to 60 s; length is a setting in `brief.md`, not a hard rule | `brief-intake`, checks |
| Modes: **Assisted** (default), **Socratic**, **Automated**. The AI never decides; the person always chooses | `docs/pipeline.md#modes`, every creative skill |
| Decision log: every creative decision and lock, authored by the person | `director-eye/references/decision-log.md` |
| Hook, captions, end card and extra aspect ratios are optional deliverables, on by default for brand films | `brief.md` `deliverables` |
| Video model: Seedance 2.0 | `tool-stack` |
| The PRD is kept in the repo and in sync | `docs/prd.md` |

## Brand update (1 Dec 2026)

The harness targets **one-minute brand films** first. (A later decision, above, restored "film" as the product word.) The pipeline was renumbered to 32 steps. Step numbers in the older sections below refer to the previous 27-step numbering.

| Decision | Where it lives |
|---|---|
| Input is a one-line prompt plus the brand's own kit (logo, colours, fonts, tone). Story and emotion aren't asked for; 2–3 concepts are proposed and the user picks one | `brief-intake` (new), steps 1 and 3 |
| Two modes, later renamed Assisted (default) and Socratic (see above) | every creative skill; set in `brief.md` |
| Four approvals: concept → script → moodboard + storyboard → brand safety, disclaimers, things to avoid and credit estimate | `docs/pipeline.md` |
| Web research for trends, working hooks and references (Firecrawl, Pinterest, Cosmos); inspiration only, never placed in outputs | `trend-research` (new), step 2 |
| Hooks, captions, end card and call to action | `hook-writer` (new), steps 5 and 30 |
| The product as a locked asset | `product-lock` (new), steps 17 and 20 |
| Storyboard of still frames before any video is generated | `shotlist-builder`, step 13 |
| Brand compliance check before generating and on the final cut | `director-eye/checks/brand-compliance.md` |
| Length flexible up to 60 s; aspect ratio chosen per video, several exports allowed | `brief-intake`, `video-making` |
| Pricing: credits used + 10% | `docs/pricing.md` |

## Restructure (1 Dec 2026)

**Goal:** one folder per skill, every fact in one place, every step of the 27-step plan covered.

### New skills

| Skill | Why it exists |
|---|---|
| `prompt-foundations` | The same prompt rules (positive phrasing, states not transitions, no real names or brands, aspect ratio as a platform setting) were restated in four skills. Locked-text rules were spread across three. Now each is written once. |
| `tool-stack` | Model facts (limits, parameters, roles) lived inside Lira, the Seedance skill, costume-designer and the pitch deck. Tan's tool list now has one home, with routing by pipeline step. |
| `sound-designer` | Steps 5–7, 23 and 24 had no skill. It owns voices (scratch and final), temp sound, the radio cut and the cue sheet. |
| `video-making` | Step 25 pointed to Claude's built-in example skill, which isn't in the repo. Rewritten here as ffmpeg recipes for conforming, joining and frame extraction for checks. |
| `my-design-taste`, `tanrain-repurpose` | Named in the plan but not shared yet. Placeholders say what each must contain; Tan supplies the content. |

### Conflicts resolved

| Conflict | Resolution |
|---|---|
| screenwriter and character-developer both asked for want and need | character-developer owns want, need and cost on the body (step 11). screenwriter keeps story function: role, flaw, turning points, relationships, speech identity. |
| costume-designer and character-developer both designed outfits | costume-designer designs (step 12, candidates and locked). character-developer renders a sheet per bible outfit (step 15). Tan picks; the bible marks it locked. |
| character-developer's sheet template broke Lira's Soul 2.0 rules | One template, owned by character-developer, rewritten in Lira's style: prose, positive phrasing, no "character reference sheet", no keyword stacks. Lira links to it. |
| acting-director (play the objective) vs MICRO_BEATS (decompose the emotion) | acting-director owns both. Objective and beats come first; the physical-cue catalogue is how a beat shows on the body. |
| shotlist-builder and seedance-2-pro-director both wrote video prompts | shotlist-builder plans (breakdown, blocking, timing, grouping, HTML). seedance-2-pro-director writes every prompt, English or Chinese. |
| shotlist-builder's default style ("Lubezki × Deakins", preset palettes) overrode Tan's style prefix | The style prefix is the style block. House technical defaults apply only where the prefix is silent. No borrowed cinematographer names in prompts. |
| shotlist-builder couldn't take radio-cut timing | `cue-sheet.csv` (defined in sound-designer) is the timing contract for shots and assembly. |
| director-eye had taste notes but no checks | director-eye now holds one check list per stage plus Tan's taste notes (kept verbatim, advisory). |
| screenwriter was in Russian | Translated to English. Bilingual scripts work for any two languages. |

### Tool stack confirmed (1 Dec 2026)

| Decision | Applied in |
|---|---|
| Video: **Seedance 2.0** for action and dialogue shots, **Higgsfield Cinema Studio** for opening and establishing shots. Seedance 2.5 is not used. | `tool-stack`, `seedance-2-pro-director`, `docs/pipeline.md` |
| Prop plates: **Nano Banana Pro** (GPT Image 2 only for exact printed typography). *For the harness, superseded on 2 Dec 2026 by Kling Image 4.0 edit, since NBP is disabled on the API* | `tool-stack`, `lira-image-prompts`, `docs/pipeline.md` |
| Default aspect ratio: **16:9** | `tool-stack`, `seedance-2-pro-director/references/style-block.md` |

### Per-video choices, not house rules

The harness has to make any kind of storytelling video, so these are chosen per video instead of fixed:

| Choice | Where it's made |
|---|---|
| Story framework (McKee, Campbell, Aristotle, Save the Cat, Truby, Kishōtenketsu, short-form) | screenwriter, step 2, recorded in `synopsis.md` |
| Aspect ratio | Default 16:9; a video's style prefix can override it (e.g. 9:16 for Reels) |
| Lighting approach (e.g. practicals only) | style prefix; saved looks become presets in `seedance-2-pro-director/references/style-block.md` |

### Questions closed

| # | Question | Decision |
|---|---|---|
| 1 | Higgsfield API access | Done: one key covers every model; tested 2 Dec 2026 |

### Clarified rules

| Rule | Clarification |
|---|---|
| "No brand names in prompts" vs Lira's tech blocks ("ARRI Alexa", "Kodak Vision3") | Camera and film-stock names are allowed in the technical line. The no-brands rule covers what appears *in the frame* (logos, products, real people). |
| Style prefix in three pipelines | Written once at step 10 in three renderings: English for video, English prose for images, Chinese for 提示词 blocks. Never re-translated per shot. |
