# TanRain Studio: project context

> Claude Code reads this file automatically. It explains who Tan is, what we are building, and where everything else lives.

---

## 1. Who and why

- **Tan (Tanisha Parhi)** is a third-year student at Masters' Union who runs an independent AI filmmaking practice called **Tanrain**: AI films, commissioned content and creative consulting.
- **Tan does not code.** She designed every step of the process and owns all the creative decisions. The teammate (whoever is using this Claude Code) builds the software.
- **When talking to Tan:** explain technical choices in plain language, show her working results early, and never make up creative content (story, characters, look) on her behalf. Creative input comes from her.

## 2. What we are building (MVP)

- **A professional platform for brands to make AI films.** A brand gives a one-line idea and its brand kit (or website); the harness takes it to a finished film, with the brand approving four times: story, moodboard, storyboard, cost. Brand films are currently up to 60 seconds.
- **Like Claude Code, but for brand films:** simple to use, input in and film out, with the brand choosing only what matters (length, aspect ratios, tone, cast, colours, hook, disclaimer and the rest in [`docs/brand-experience.md`](docs/brand-experience.md)).
- **A harness** is the setup around AI models: tools, a step-by-step loop, memory and self-checks. The models make clips; the harness makes the film.

### The pitch
> "Video models make clips. Films need structure and consistency. TanRain Studio turns one line and a brand kit into a one-minute film where every step is checked against the last, so it never drifts from the brand or the story."

---

## 3. The process and the skills

- **What the brand sees** (one form, every option with its default, four approval screens, cost all the way through): [`docs/brand-experience.md`](docs/brand-experience.md).
- **The 32-step pipeline** (which skill and tool run each step, what it makes, every gate): [`docs/pipeline.md`](docs/pipeline.md). It is the single source of truth for the order of work.
- **The 22 skills** (what each owns, how they hand work to each other): [`skills/README.md`](skills/README.md). In the harness, each stage uses its skill's `SKILL.md` as the system prompt.
- **Every check** the harness runs: [`skills/director-eye/checks/`](skills/director-eye/checks/).
- **Why things are structured this way:** [`docs/decisions.md`](docs/decisions.md). **What the end-to-end test proved:** [`docs/test-run.md`](docs/test-run.md).
- **How the harness software is built** (components, state, check engine, API, build order): [`docs/lld.md`](docs/lld.md).

---

## 4. What to build: the automated check chain

**Inputs:** a one-line prompt and the brand kit. The harness proposes story concepts; the brand approves at four points (story, moodboard, storyboard, cost). Full flow: [`docs/pipeline.md`](docs/pipeline.md); the idea in one page: [`docs/one-pager.md`](docs/one-pager.md).

Every step is checked against what was approved before it, so nothing drifts. All 32 steps have a check; the main ones:

| Steps | Stage | Checked against | If it fails |
|---|---|---|---|
| 1–3 | Brief, research, concepts | The prompt and brand kit; no invented brand facts. **User picks a concept** | brief-intake asks only what's missing; new options |
| 4–9 | Script, hook, voice-only cut | The concept; every scene turns, length within the brief (brand films ≤60 s). **User approves the script** | Back to screenwriter / hook-writer |
| 10–13 | Moodboard, style prefix, storyboard | Brief, brand kit, research. **User approves look + storyboard** | User says what's off, rebuilt |
| 14–17 | Characters, wardrobe, acting, product | Script, style prefix, brand kit; label text exact | Owner skill fixes the document |
| 18–20 | Reference images | Moodboard; same face on every sheet; product matches the bible; no stray text | shot-doctor picks the repair: image edit or regenerate |
| 21–26 | Shot plan, brand safety, cost | Script, cue sheet, storyboard, locked text. **User approves disclaimers, things to avoid, credit estimate** | Re-plan the scene |
| 27 | Generated shots | Blocking, plates, product, look, colour, story order | shot-doctor picks the cheapest repair (trim, colour match, reference swap, prompt repair), **max 3 tries per shot**, then the user |
| 28–30 | Sound, assembly, captions, exports | Cue sheet, everything above, brand compliance | Send the shot or file back |

Every check list: [`skills/director-eye/checks/`](skills/director-eye/checks/); the full step-to-check map: [`skills/director-eye/SKILL.md`](skills/director-eye/SKILL.md#pipeline-checks).

### Design rules
- **Gates are enforced in code, not remembered.** For example, video generation literally can't run until every sheet is marked `locked`.
- **Locked text is pasted word for word.** Style prefix, wardrobe phrases and voice prompts are stored once and inserted unchanged. Never paraphrase them.
- **Every check is a written pass/fail list**, not "does it match?". They live in `skills/director-eye/checks/`.
- **Use code for what can be measured.** Face similarity across sheets and frames (embeddings), shot lengths against radio cut timings, file and resolution specs.
- **Use a vision model for judgment calls.** Mood, look and whether the acting reads as human. It looks at still frames pulled from each clip, so it can't judge motion or timing the way a person can. Tan should still look at the final film.
- **Project state is saved to disk.** What's locked, what's approved, which shots failed and why. This lets the harness keep going across sessions.
- **Show progress live.** Each check's pass or fail, and the retry it triggered, is the most impressive part.

### What Claude can do mechanically in finishing (stage 5)
Assembly onto the radio cut timeline, trimming the slow start and end of AI clips by rule, matching colour between shots, applying a LUT built from the colour board, film grain, upscaling, loudness normalisation (e.g. −14 LUFS for social), and platform export, all through ffmpeg. The fine cut, the final look and approval stay with Tan.

---

## 5. Building it

- **Design:** [`docs/lld.md`](docs/lld.md). **Order of work, milestone by milestone:** [`docs/build-plan.md`](docs/build-plan.md).
- **Stack:** Python (FastAPI) backend, React frontend, OpenAI API for the harness's thinking (Anthropic switchable by config), Higgsfield for images and video, ElevenLabs for voice and music, ffmpeg for finishing.
- **Replay first:** development and demos run on the recorded test run ([`docs/test-run.md`](docs/test-run.md)) at no cost; real providers are switched on per environment.
- **Keys** live only in environment variables, never in code, chat or commits.
- **How to start or continue the build, and the build status:** [`docs/build-plan.md`](docs/build-plan.md#starting-or-continuing-the-build). Work is committed and pushed to `main` piece by piece, never all at once.

**Optional extras (Reactor, docs.reactor.inc), not in v1.** Real-time models billed per second of GPU time (prices from Reactor's price list, 30 Nov 2026): FastH3-Omni ($0.025/s) for animatic previews at 1344×768; LingBot World 2 ($0.007/s) to walk through a location for new angles; LTX ($0.03/s) for a low-resolution lip-sync preview; LongLive-2.0 ($0.0017/s) for a very cheap text-only animatic without consistent characters. Their resolutions are too low for final shots.

---

## 6. What already exists

**TanRain Studio app** (Tan's earlier prototype, shared as a zip, not in this repo yet): `index.html` + `server.py` (Python) + `install.sh` + a readme. It has 10 "rooms" from Research to Deliver, with a checklist and notes in each, ready-made prompts to copy into Claude, a YouTube/Pinterest reference downloader that saves into project folders, and a "no video until plates are locked" rule. **It doesn't call any AI model, pass outputs between steps, or check anything yet.** Tan does all of that by hand. The harness is what turns this into automation. Reuse the room structure and the Python server if that helps.

## 7. Not in v1
- No moving animatic before final generation (the storyboard is stills only). A cheap animatic would save more credits.
- No lip sync, video VFX/compositing, or full finishing step (grain, upscaling, mastering).

## 8. Glossary
- **Plates / sheets:** locked reference images of characters, locations and props that every generation must match.
- **Locked phrase:** exact text (e.g. a garment description) pasted word for word into every prompt.
- **Style prefix:** a fixed text block at the start of every prompt that keeps the look consistent.
- **Faceless anchor:** a wide shot of the character with no visible face, used as a body and silhouette reference.
- **Radio cut:** the whole film as audio only. It sets the pacing and every shot's length.
- **Blocking:** where the characters and camera are placed in a scene.
- **R2V:** reference-to-video generation (Seedance 2.0 with the plates as references).
- **NBP:** Nano Banana Pro (image edits). **Soul 2.0 / Soul Cinema / AI Cast:** Higgsfield image models.
- **Gate:** a hard stop that the next stage can't pass until approved.
