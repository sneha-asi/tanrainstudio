# TanRain Studio — Product Requirements Document

Author: Tan · Updated 1 Dec 2026 to match the repo.

## 1. Summary

TanRain Studio is a single workspace for making an AI film from first idea to final export. It holds every step of pre-production, production and post-production in one place, stores every asset the project produces, and always shows what comes next.

It automates the repetitive craft that doesn't need a person sitting over it: character, outfit, state, prop, product and location sheets, shot prompts, continuity checks, assembly. It does not take creative decisions. On creative steps the assistant drafts options (Assisted) or only asks questions (Socratic) until the person decides; then it locks that decision and carries it through every later step.

Today it makes **one-minute brand films** from a one-line idea and a brand kit. The same pipeline scales to longer films.

The result: consistent characters, product and style that belong to the person's own story, at the speed of automation, without collapsing into generic input-to-output AI video.

## 2. Problem

1. **No one-stop platform.** Script, boards, character design, image and video generation, sound and edit each live in a different tool. Assets scatter and the process is hard to repeat.
2. **Repetitive manual work.** Sheets, variations and per-shot prompts are made by hand one generation at a time, though the rules for making them are known.
3. **Consistency breaks.** Without locked references carried between steps, faces, outfits, the product and the look drift from shot to shot, and the drift is caught only after paying for generation.
4. **Assistants hand out answers.** Brainstorming tools supply the idea, look and character; the film reflects the model's defaults, not the person's story.
5. **Fully automated pipelines remove agency.** One-click story-to-video tools are fast, but the person stops directing and starts accepting.
6. **A steep learning curve.** Filmmakers, writers and marketers know story or brand, not prompt engineering, model routing or consistency tricks.

## 3. Product principles

1. **The AI never decides; the person always chooses.** In Assisted mode it drafts options, in Socratic mode it only asks. Every creative decision is logged with the person as author.
2. **Automate the craft, not the taste.** Anything with known rules (sheet layouts, prompt structure, model routing, checks, assembly) is automated. Anything that makes the film this person's film stays with the person.
3. **Decide once, then lock.** Style prefix, wardrobe phrases, product phrase, plates and voice prompts are locked once and reused word for word.
4. **Gates before spend.** Expensive steps can't start until their inputs are locked. No video is generated until every plate is locked and the credit estimate is approved.
5. **Everything in one place.** Every step, decision, asset and generation lives in the project workspace, in order.

## 4. Goals and success criteria

| Goal | How we will know it worked |
|---|---|
| Automate the manual work of pre-production | All sheets are generated from locked decisions without the person writing prompts |
| One-stop platform | A project goes from idea to exported film without leaving the workspace; every asset is stored in the project |
| Ease the process, not the creativity | Every creative decision in the decision log is authored by the person |
| An assistant for the whole process | At every step the person sees what's done, what's next, and can ask for help |
| A skill at every step | Each step has a skill encoding established craft and a director-eye check |
| Human in the loop once or twice per step | At most two approval rounds before a lock; after locking, dependent steps run without prompts |
| Consistent characters, product and style | Generated shots pass the continuity check against the locked plates before the edit |
| Output that isn't generic | Every film carries a style prefix and references chosen by the person; measured as below |
| Low learning curve | A filmmaker, writer or marketer completes a project with no prompt-engineering knowledge |

**Measuring "not generic":** (a) every creative decision in the log is authored by the person; (b) image-embedding distance between our frames and a one-prompt baseline for the same brief; (c) blind A/B preference against the one-prompt baseline.

**Non-goals:** a whole film from one prompt with no choices made by the person; replacing professional editing software for the final creative cut; training or hosting models.

## 5. Users

| Persona | Needs | Notes |
|---|---|---|
| Brand marketing and content teams | Consistent branded films at volume; reusable characters, product and look | **Current focus.** Brand kit doubles as a brand lock; needs approvals, compliance and cost control |
| AI filmmaker | A faster, repeatable pipeline; their own style protected | Knows the tools; loses time to asset work and drift |
| Traditional filmmaker or writer | Bring their own stories to life without prompt engineering | Strong on story; needs the workflow to explain itself |

## 6. User journeys

1. **New brand film (primary).** One-line idea + brand kit → brief and research → pick a concept → script locked after the voice-only cut → look and storyboard approved → characters, wardrobe, acting, product locked → plates generated and locked → shots planned, brand safety and credit estimate approved → shots generated, checked, repaired → final sound and assembly (hook, captions, end card, extra aspect ratios if wanted) → final creative pass → export.
2. **Thinking mode (Socratic).** On any creative step the person asks for help; the assistant asks one question at a time, gives search keywords, and checks what the person brings; if asked to decide, it hands back a sharper question.
3. **Automated asset generation.** A locked decision triggers the full sheet set in fixed order; each sheet is checked; the person approves or returns one with a note.
4. **Generate and check loop.** Each shot generates with plates as references → checked → failures repaired and regenerated (max 3) → still failing goes to the person with the reason.
5. **Returning to a project.** The workspace shows the current step, what's locked, what's waiting for approval and what failed.

## 7. The workspace

Nine stages, 32 steps, in fixed order: [`pipeline.md`](pipeline.md). Modes: **Assisted** (default for creative steps), **Socratic** (creative steps, ask-only), **Automated** (craft steps, always checked). Four approvals: concept, script, look + storyboard, go-ahead with credit estimate. **director-eye** checks every step ([checks](../skills/director-eye/checks/)).

Skills encode established craft rather than model defaults: a story framework chosen per film (McKee, Campbell, Aristotle, Save the Cat, Truby, Kishōtenketsu), costume-department continuity, stage acting technique.

## 8. Functional requirements

P0 is the minimum product, P1 completes the pipeline, P2 extends it. "Skill" = built as a Claude skill in this repo; "App" = wired into the workspace.

| ID | Requirement | Priority | Status |
|---|---|---|---|
| F1 | Project workspace covering every stage, showing current step, done and next | P0 | Prototype app (10 rooms) |
| F2 | Asset library per project with locked/draft status and versions (`films/<film>/`) | P0 | Specified in pipeline; app partial |
| F3 | Creative assistant with Assisted and Socratic modes; never decides | P0 | Skills |
| F4 | A skill at every step with its own check | P0 | Skills (22) + director-eye checks for all 32 steps, with working CODE check tools |
| F5 | Locks: style prefix, wardrobe and product phrases, plates, voice prompts injected word for word | P0 | Skill (prompt-foundations) |
| F6 | Gates: radio-cut timing, verified boards, plates before video, credit approval | P0 | Specified; app partial (plate gate) |
| F7 | Automated sheet generation in fixed order, incl. product sheet | P0 | Skills (character-developer, product-lock, lira-image-prompts) |
| F8 | Shot planning: storyboard, asset mapping, blocking, prompts timed to the cue sheet | P0 | Skills (shotlist-builder, seedance-2-pro-director) |
| F9 | Generate and check loop with repair, retry limit, escalation | P0 | Skills + shot-doctor; build milestone M6 |
| F10 | Approval points with each decision logged as authored by the person | P0 | Specified |
| F11 | Decision log | P0 | Format specified (director-eye) |
| F12 | Image fix lane: Kling Image 4.0 edit → regenerate in the harness (manual: NBP → Seedream → GPT Image 2) | P1 | Skill |
| F25 | Failure triage: root cause and cheapest repair for every failed plate or shot; repair library that grows per film | P0 | Skill (shot-doctor) |
| F26 | Colour consistency: per-beat colour targets, shot matching, colour checks at every cut | P1 | Skill (colourist), tools tested |
| F28 | Brand experience: one form (2 required fields, every other option optional with a default), four approval screens, running cost, changes with a cost preview — [brand-experience.md](brand-experience.md) | P0 | Specified |
| F29 | Brand kit from a website link: logo, colours, fonts, tone, products read from the site and confirmed by the brand | P1 | Specified (Firecrawl) |
| F27 | Story-order and clarity checks: no element before its beat, beat contract, stranger test, emotional arc | P0 | director-eye checks + lint tool |
| F13 | Voice-only cut: scratch voice, temp sound, cue sheet | P1 | Skill (sound-designer) |
| F14 | Final voices and sound design | P1 | Skill (sound-designer) |
| F15 | Automated assembly: join, captions, end card, loudness, aspect-ratio exports | P1 | Skill (video-making), recipes tested |
| F16 | Research and reference collection (Firecrawl, Pinterest, Cosmos) | P1 | Skill (trend-research) |
| F17 | Cost preview: credit estimate approved before generation | P1 | Skill (brief-intake) |
| F18 | Brief intake from a one-line idea + brand kit; concept options | P0 | Skill (brief-intake) |
| F19 | Product lock and brand compliance | P0 | Skills (product-lock, director-eye) |
| F20 | Optional hook, captions, end card | P1 | Skill (hook-writer) |
| F21 | Release: pitch deck and posts | P2 | Skills (ai-film-pitch-deck, tanrain-repurpose placeholder) |
| F22 | Team workspaces: shared projects, roles, approvals, brand kit reused | P2 | Planned |
| F23 | Fast previs: animatics before final generation | P2 | Exploring |
| F24 | Longer films beyond one minute | P2 | Pipeline supports it; length cap is a setting |

## 9. Non-functional requirements

- **Creative agency:** no feature authors a creative decision without the person's explicit choice.
- **Consistency:** locked text is injected exactly as written; plates are the single source of truth.
- **Cost control:** credits estimated before every batch; hard retry limit per shot; every call logged.
- **Reliability:** every generation and check is retried on failure and resumable.
- **Observability:** every generation, check, retry and approval is logged per project.
- **Learnability:** each step explains itself in plain language.
- **Security and privacy:** API keys never hard-coded or exposed in the browser; stories, plates and prompts stay private; prompts never appear in shared outputs.
- **Rights and likeness:** research is for private inspiration only; no prompt names a real person; faces are checked to stay original; music is licensed for commercial use.

## 10. Dependencies and assumptions

| Step | Tool |
|---|---|
| Screenwriting and all skills | OpenAI API (default) or Anthropic, through one interface |
| Voices | ElevenLabs |
| Music | ElevenLabs Music; licensed free tracks (Pixabay Music) as fallback |
| References and research | Brand website reader; Firecrawl, Pinterest, Cosmos |
| Image and video generation | Higgsfield (one API) |
| Characters | Soul 2.0; other views as Kling Image 4.0 edits of the master |
| Locations | Soul Cinema |
| Props, product, edits, variations | Kling Image 4.0 edit, Qwen Image 3 edit (Nano Banana Pro is disabled on the API) |
| Opening and establishing shots | Seedance 2.0 in v1; Cinema Studio once tested |
| Action and dialogue shots | Seedance 2.0 |
| Assembly | ffmpeg; final creative pass in DaVinci Resolve |

Assumptions: the brand supplies its brand kit; models are reached through the Higgsfield API, billed per credit; plates lock before any video; a vision model compares frames with plates reliably enough to catch drift; skills are instruction sets running on Claude, not trained models.

## 11. Decisions

| Question | Decision |
|---|---|
| Does the AI ever decide? | No. It drafts options (Assisted) or asks (Socratic); the person chooses; the log records it |
| Default mode | Assisted |
| Approval rounds per step | One or two, then lock |
| When can video generation start? | After every plate is locked and the credit estimate is approved |
| What comes before visuals? | A voice-only cut that locks every shot's length |
| What checks quality? | director-eye, at every step |
| Film length | Set per film; brand films currently up to 60 s |
| Pricing | Credits used + 10% ([pricing](pricing.md)) |
| Desktop or web? | Web app: React frontend, Python (FastAPI) backend; runs locally first, hosted later |
| Which AI model runs the harness's thinking? | OpenAI API by default, Anthropic switchable by config ([lld.md](lld.md#81-llm-provider-interface)) |
| How is it a harness? | Tools (skills + models), a fixed loop (32 steps), memory (project state on disk), self-checks (director-eye), recovery (repair and retry), gates (nothing expensive before its inputs lock). The model makes shots; the harness makes the film |

Higgsfield access and per-model prices are confirmed (tested 2 Dec 2026; prices come from Higgsfield's free estimate call per request).
