# Low-level design: TanRain Studio harness

How the software is built: components, data, interfaces. The *what* is in [`pipeline.md`](pipeline.md) (32 steps), [`prd.md`](prd.md) and [`brand-experience.md`](brand-experience.md) (what the brand sees); the checks are in [`skills/director-eye/checks/`](../skills/director-eye/checks/). The order of work is in [`build-plan.md`](build-plan.md).

## 1. Scope

| Version | What | Steps |
|---|---|---|
| **v1 (MVP)** | Brand films up to 60 s: the brand form, four approvals, generation with checks and repair, sound, assembly, every format | 1–30 (31–32 off) |
| Later | Private file storage, teams and roles, hosted multi-tenant service, longer films, animatics, lip sync | — |

Design rule from the PRD: **everything that can be enforced in code is enforced in code**: gates, locked-text injection, story order, length, face, text and colour checks, retry limits, budget caps.

## 2. Architecture

```
 Browser (React app)                        Server
┌────────────────────────┐  REST + SSE  ┌────────────────────────────────────────────────┐
│ Brand view:            │ ◀──────────▶ │ FastAPI app                                    │
│  form · 4 approvals ·  │              │  ├─ Orchestrator ── Step registry (32 steps)   │
│  film · cost           │              │  │     ├─ Executors: LLM · Image · Video ·     │
│ Studio view:           │              │  │     │   Voice · Music · Web · Media · Approval
│  steps · checks · log  │              │  │     ├─ PromptAssembler (locked text)        │
└────────────────────────┘              │  │     ├─ CheckEngine (CODE · TEXT · VISION)   │
                                        │  │     └─ ShotDoctor (repair choice)           │
                                        │  ├─ Adapters: LLM (OpenAI) · Higgsfield ·      │
                                        │  │   ElevenLabs · Web reader · Fake            │
                                        │  ├─ EventBus ──▶ SSE                           │
                                        │  └─ Store: films/<film>/ (files + JSON)        │
                                        └────────────────────────────────────────────────┘
```

One server process; long jobs run as asyncio tasks inside it. All state is files on disk, so a restart resumes where it stopped.

## 3. Tech stack

| Part | Choice | Why |
|---|---|---|
| Backend language | Python 3.11+ | Check tools, ffmpeg tooling and face/OCR libraries are already Python |
| Server | FastAPI + uvicorn | Async, typed, SSE via `StreamingResponse` |
| Schemas | `pydantic` v2 | Step I/O, structured LLM outputs, state file |
| LLM | **OpenAI API** (`openai` SDK, Responses API with structured outputs), model set by `LLM_MODEL` | Chosen by the team. Behind a provider interface (§8.1), so Claude can be switched in by config |
| HTTP | `httpx` (async) | Higgsfield, ElevenLabs, website reading |
| Checks | `insightface`, `onnxruntime`, `opencv-python-headless`, `rapidocr-onnxruntime`, `numpy`, `pillow` | The tested tools in `director-eye/tools/` and `colourist/tools/` |
| Media | ffmpeg / ffprobe (CLI) | Recipes tested in `skills/video-making/references/ffmpeg-recipes.md` |
| Frontend | React + TypeScript + Vite + Tailwind CSS | A professional brand-facing app with several screens; fast to build, typed against the API |
| Tests | `pytest` (backend), Vitest + Playwright (frontend) | Every milestone ships with tests |

**Secrets** come from environment variables only: `OPENAI_API_KEY`, `HIGGSFIELD_API_KEY` (`key_id:key_secret`), `ELEVENLABS_API_KEY`, and optionally `FIRECRAWL_API_KEY`. Locally they live in `.env` (gitignored). They are never written into a film folder, a log or the browser.

## 4. Code layout

```
backend/
├── app.py                 FastAPI app, routes, SSE
├── config.py              env vars, model IDs, thresholds (tunable), defaults from brand-experience.md
├── store.py               film folder I/O, atomic writes, state.json, JSONL append
├── events.py              EventBus (asyncio queues per film)
├── registry.py            the 32 steps as data (§5)
├── orchestrator.py        state machine, gates, invalidation, parallelism, budget
├── skills.py              loads SKILL.md + references as system prompts
├── assembler.py           PromptAssembler: locked text in, exact-match verified
├── cost.py                ranges, estimates, actuals, change previews (§10)
├── executors/
│   ├── llm.py             structured LLM calls through the provider interface
│   ├── image.py           Higgsfield images: Soul 2.0, Soul Cinema, Kling edit, Qwen edit
│   ├── video.py           Higgsfield video: Seedance 2.0 reference-to-video
│   ├── voice.py           ElevenLabs text-to-speech
│   ├── music.py           ElevenLabs Music, or licensed track suggestions (§8.4)
│   ├── web.py             reads a brand's public website into a draft brand kit
│   ├── media.py           ffmpeg recipes (conform, trim, concat, captions, end card, reframe, frames)
│   └── approval.py        waits for the brand
├── checks/
│   ├── engine.py          parses checks/*.md tables, runs items, writes verdicts
│   ├── code_checks.py     CODE items keyed by ID; wraps the tools in skills/*/tools/
│   └── judge.py           TEXT and VISION items through the LLM
├── repair.py              ShotDoctor: failure class → repair rung → owner (skills/shot-doctor)
├── adapters/
│   ├── llm_openai.py  llm_anthropic.py   one interface, two providers
│   ├── higgsfield.py  elevenlabs.py  firecrawl.py
│   └── fake.py            replay adapter: serves a recorded run, no network, no credits
└── tests/
frontend/
├── src/
│   ├── api/               typed client for §11 + SSE hook
│   ├── brand/             Form, Story, Moodboard, Storyboard, Cost, Film, ChangeDialog
│   ├── studio/            StepList, CheckLog, ShotCard, DecisionLog
│   └── components/        shared UI: CostBadge, ApproveBar, OptionCard, Toggle, MediaViewer
└── tests/
fixtures/
└── replay/stargazing/     the recorded test run (images, clips, verdicts, events) for replay mode
```

## 5. Step registry

Each pipeline step is one record. The orchestrator knows nothing step-specific.

```python
class Step(BaseModel):
    id: int                       # 1..32, from docs/pipeline.md
    name: str
    skill: str | None             # folder under skills/
    references: list[str] = []    # skill reference files to add to the system prompt
    kind: Literal["llm", "image", "video", "voice", "music", "web", "media", "approval"]
    mode: Literal["assisted", "socratic", "automated"]   # creative steps read brief.md
    inputs: list[str]             # artifact paths that must exist and be locked
    outputs: list[str]            # artifact paths this step writes
    check: str | None             # e.g. "director-eye/checks/story.md#ST"
    approval: Literal["story", "moodboard", "storyboard", "cost"] | None
    optional_if: str | None       # e.g. "deliverables.hook" in brief.md
    parallel: bool = False        # e.g. step 27 runs per shot
```

The four brand stops map to the pipeline's approvals: **story** = A + B, **moodboard** and **storyboard** = C, **cost** = D ([brand-experience.md](brand-experience.md#the-flow)).

| id | kind | skill | inputs → outputs | check | approval |
|---|---|---|---|---|---|
| 1 | web + llm | brief-intake | form, `brand/` or website → `brief.md` | brief.md BR | — |
| 3 | llm | brief-intake | `brief.md`, `research/` → `concepts.md`, `premise.md` | brief.md CO | story (pick) |
| 6 | llm | screenwriter | `beat-outline.md` → `script.md`, `line-timing.md`, `setups.csv` | story.md ST | — |
| 9 | media | sound-designer | voices, temp sound → `radio-cut.wav`, `cue-sheet.csv` | radio-cut.md R | story (approve) |
| 12 | llm | moodboarding | `handoff.md`, `boards/` → `style-prefix.md` | look.md M | moodboard |
| 13 | image | shotlist-builder + lira | `cue-sheet.csv`, `style-prefix.md` → `storyboard/`, `grade/targets.json` | look.md SB | storyboard |
| 18 | image | character-developer + lira | `characters/*/brief.md`, `wardrobe-bible.md` → `plates/characters/*/master.png` | plates.md S | — |
| 26 | llm | brief-intake + director-eye | shotlist, prices → `safety.md`, `cost-estimate.md` | brand-compliance.md BC | cost |
| 27 | video | seedance-2-pro-director | `shotlist/`, `plates/` → `clips/` | shots.md G, story-order.md SO | — |

## 6. Film folder and state

The folder layout is fixed by [`pipeline.md` → Artifacts](pipeline.md#artifacts). The harness adds:

```jsonc
// films/<film>/state.json  (rewritten atomically after every transition)
{
  "film": "diwali-candles",
  "mode": "assisted",
  "steps": {
    "18": {"status": "checking", "attempt": 1},
    "27": {"status": "running", "shots": {"01-01": {"status": "repairing", "attempt": 2, "job_id": "…"}}}
  },
  "locks": {"style-prefix.md": "sha256:…", "wardrobe-bible.md": "sha256:…"},
  "cost": {"range": [4.0, 9.0], "estimate": 6.1, "approved": 6.1, "used": 4.5, "cap": 10.0}
}
```

**Step status:** `waiting → running → checking → (needs_approval →) locked`. Side states: `failed` (BLOCK item failed, will retry), `needs_user` (retry limit hit, budget short or locked text at fault), `stale` (an input changed), `skipped` (option switched off).

**Logs (append-only JSONL):** `checks/verdicts.jsonl` ([verdict format](../skills/director-eye/checks/verdict-format.md)), `checks/repairs.jsonl` (shot-doctor), `decision-log.jsonl` ([format](../skills/director-eye/references/decision-log.md)), `credits.jsonl`, `jobs.jsonl` (every provider job ID, written the moment it is accepted), `events.jsonl` (everything the UI showed, for replay).

**Locks.** Locking an artifact records its SHA-256. Every executor verifies the hashes of its inputs before running; a mismatch blocks the step.

## 7. Orchestrator

```
loop:
  for step in registry (in order):
    if status in {locked, skipped}: continue
    if optional_if and switched off in brief.md: mark skipped; continue
    if any input not locked: wait                         ← the gate
    if step costs money: require balance and budget       ← G0, cap
    run executor → write outputs → status = checking
    run CheckEngine(step.check) → verdicts
    if any BLOCK failed: ShotDoctor (§9) → repair or needs_user
    elif step.approval: status = needs_approval → wait for the brand
    else: lock outputs → status = locked
```

- **Parallelism:** steps marked `parallel` fan out under an `asyncio.Semaphore` (default 3, `HIGGSFIELD_CONCURRENCY`). A `429 account_queue_full` waits for `Retry-After`; a `503` retries with backoff.
- **Changes after approval:** a dependency graph is built from `inputs`/`outputs`. When the brand changes something, the harness lists the steps that would go `stale` and their cost (§10), waits for a yes, then re-runs only those. For step 27 this is per shot.
- **Resume:** on start-up, `running` and `checking` steps return to their last durable state. Provider job IDs are read from `jobs.jsonl`, so a job that finished while the server was down is downloaded, not paid for twice.

## 8. Executors

### 8.1 LLM (provider interface)

```python
class LLMProvider(Protocol):
    async def parse(self, system: str, content: list[Part], schema: type[BaseModel],
                    effort: Literal["low", "medium", "high"]) -> BaseModel   # raises Refused
```

- **Default provider: OpenAI.** `client.responses.parse(model=LLM_MODEL, instructions=system, input=content, text_format=schema)`; the parsed object is written to the artifact. Images go in as `input_image` parts. A refusal raises `Refused`, and the step goes to `needs_user` with the reason.
- **Second provider: Anthropic**, same interface (`messages.parse`), selected by `LLM_PROVIDER=anthropic`. The skills were first tested with Claude; switching providers means re-running the recorded test case and comparing check verdicts before trusting it.
- **System prompt** = the step's `SKILL.md` plus its listed references, in a fixed order, identical for every call to that step (so the provider's prompt caching applies).
- **Content** = the input artifacts, then the instruction for this step and the mode.
- **Mode guard:** in Socratic mode the schema has only a `questions` field; in Assisted mode it is `options: list[Option]` (2–3). The brand's pick is written to `decision-log.jsonl` with `author: "person"`. The model can't return a creative decision the schema doesn't allow.

### 8.2 PromptAssembler (locked text)

Locked text is **never written by the model**. The model writes the variable parts of a prompt; the assembler builds the final prompt in the order defined in [`locked-text.md`](../skills/prompt-foundations/references/locked-text.md):

```python
def assemble_video_prompt(shot, film) -> str:
    parts = [
      film.style_prefix,                         # locked, verbatim
      shot.output_settings, shot.reference_plan, shot.spatial_map,
      *[anchor(c, film) for c in shot.characters],  # identity + locked wardrobe phrase + state
      shot.acting, shot.action, shot.camera, shot.environment,
      audio(shot, film),                         # voice prompt verbatim if speaking
      continuity(shot, film), shot.final_frame,
    ]
    prompt = "\n\n".join(p for p in parts if p)
    verify_locked_substrings(prompt, film, shot)   # checks B7–B9, B14
    story_order_lint(prompt, shot.beat, film)      # check SO2, before any spend
    return prompt
```

Either check failing blocks the step before money is spent.

### 8.3 Image and video (Higgsfield)

```python
class GenJob(BaseModel):
    job_id: str; model: str; prompt: str
    refs: list[str]; params: dict; status: str; output: str | None; cost: float | None

class HiggsfieldAdapter:
    async def estimate(self, model, body) -> float          # free price check
    async def submit(self, model, body) -> GenJob           # writes jobs.jsonl before returning
    async def poll(self, job: GenJob) -> GenJob
    async def download(self, job: GenJob, dest: Path) -> Path
    async def upload(self, path: Path) -> str               # brand's own image → Higgsfield-hosted URL
    async def delete(self, job: GenJob) -> None             # removes a job's output from Higgsfield
```

- **Models (all tested, [higgsfield-api.md](../skills/tool-stack/references/higgsfield-api.md)):** characters `higgsfield-ai/soul/v2/standard`; locations and storyboard `higgsfield-ai/soul/cinema`; props, product, fixes and extra views of a character `kling-image/v4.0/edit`; fast variations `alibaba/qwen-image-3/edit`; every shot `bytedance/seedance-2.0/reference-to-video` (establishing shots included). Always send `aspect_ratio`.
- **Reference images (MVP).** Every image made in the pipeline already has a Higgsfield link, which is passed straight in as a reference (tested). The brand's own images (product photos, an uploaded face) go through Higgsfield's file upload to get a link; this is confirmed in milestone M4, when first needed. Every output is downloaded to the film folder at once (links expire after 7 days), and the film's jobs are deleted from Higgsfield with `DELETE /requests/{id}` once the film is delivered. Private storage of our own comes after the MVP.
- **Every submit** sends an `Idempotency-Key` derived from `(film, step, shot, attempt)`, so a retried request is never paid for twice.
- **Replay mode:** `FakeAdapter` serves the recorded test run from `fixtures/replay/` after realistic delays. Development and demos run on it at no cost; real providers are switched on per environment.

### 8.4 Voice, music, website, media

- **Voice (ElevenLabs):** one call per line, settings from the locked voice prompt, output `<beat_id>_<character>.wav`; duration compared to the cue-sheet slot (FS3).
- **Music:** first ElevenLabs Music with the mood, length and cue points from the cue sheet. If the account's plan refuses it, the executor searches free commercial-use libraries (Pixabay Music first) and shows the brand 3 tracks with their licence; the brand picks; the track and its licence go into the asset log. The brand's own track or sonic logo is used when supplied.
- **Website reader:** fetches the brand's public pages with `httpx` and extracts logo, colours (CSS and images), fonts, tone (copy) and products into a draft brand kit; uses Firecrawl instead when `FIRECRAWL_API_KEY` is set. The brand confirms or fixes the draft on the form. Uploaded brand kits stay private to that brand's film folders.
- **Media:** wrappers around the tested recipes: `probe`, `conform`, `trim_to_cue`, `concat`, `mux_audio`, `loudnorm`, `extract_frames`, `burn_captions`, `end_card`, `reframe`, plus colourist's `colour_match` and the film-wide look pass.

### 8.5 Approval

Sets `needs_approval`, pushes an event with what's being approved, and waits. Approve → lock + decision-log line. Ask for changes (with a comment) → the comment goes into that stage's next LLM call; after two rounds the brand edits the artifact directly.

## 9. Check engine and repair

- **Source of truth:** the markdown tables in [`skills/director-eye/checks/`](../skills/director-eye/checks/). At start-up `engine.py` parses each row into `CheckItem(id, text, method, severity)`. Changing a check list changes the harness, with no code edit, except for new CODE items.
- **CODE items** dispatch to `code_checks.py` by ID, which wraps the tested tools: `face_check.py` (S1–S3, G3), `text_check.py` (S21, G18), `story_order_lint.py` (SO2, B16), `colour_stats.py` (G19, F7), plus ffprobe checks (G1, G2, F1, F3). Thresholds live in `config.py` with the calibrated defaults from the check files.
- **TEXT and VISION items** are batched per step into one LLM call with the items, the artifacts (frames as images) and a schema returning one verdict per item ID.
- **HUMAN items** become approvals (§8.5).
- **Verdicts** go to `verdicts.jsonl`; a step passes when every BLOCK item passes. Items for switched-off options return `skipped`.

**Repair (ShotDoctor).** A failed BLOCK item goes to `repair.py`, which follows [`shot-doctor`](../skills/shot-doctor/SKILL.md):

```
for asset in failed (parallel):
  for attempt in 1..3:
    plan = llm(shot-doctor + failure-taxonomy + repair-library, failing items + frames)
    match plan.rung:
      "trim"      → media.trim                       (free)
      "colour"    → colourist.colour_match           (free)
      "edit"      → image edit (Kling)               (lira fix lane)
      "reference" → swap refs, regenerate
      "prompt"    → llm(seedance-2-pro-director + repair-loop) → patch variable parts → regenerate
      "split"     → shotlist-builder splits the shot → regenerate both
      "ask"       → needs_user (locked text at fault, budget short)
    re-run failed checks + identity checks; log to repairs.jsonl
    if all BLOCK pass: lock; break
  else: needs_user (reason = what kept failing)
```

## 10. Cost

- **Prices** come from the provider's free `estimate` call per request, never from a hard-coded table.
- **Range after the form:** scenes and shots estimated from length (one shot per 5–6 s), × price per second at the chosen quality, × 1.5 expected attempts, + images; shown as low–high.
- **Narrowed** after the story (beats known) and the storyboard (shots and lengths known).
- **Estimate at the cost stop:** Σ `estimate()` over every planned generation; the maximum assumes 3 attempts per shot. The brand approves it.
- **During generation:** `G0` checks balance ≥ the next batch; spend reaching the approved estimate × 1.25, or the brand's cap, pauses and asks.
- **Changes:** a change preview sums the estimates of the steps it would re-run.
- **Bill** = credits used × 1.10 ([pricing](pricing.md)); every call is logged in `credits.jsonl`.

## 11. Server API

| Method | Path | Does |
|---|---|---|
| `POST` | `/films` | Create a film from the form: `{idea, brand_kit (upload) or website, options}` (options and defaults: [brand-experience.md](brand-experience.md#the-form)) |
| `POST` | `/brand/read` | Read a website into a draft brand kit for the form to show |
| `GET` | `/films/{id}` | State, the current stop, the artifact list, cost |
| `GET` | `/films/{id}/events` | SSE: step status, check verdicts, repairs, cost |
| `POST` | `/films/{id}/run` | Run until the next stop, failure or budget pause |
| `GET` | `/films/{id}/stops/{stop}` | Everything the brand screen for `story`, `moodboard`, `storyboard` or `cost` shows |
| `POST` | `/films/{id}/stops/{stop}/approve` | Body: `{choice?, note?}`; locks, writes the decision log |
| `POST` | `/films/{id}/stops/{stop}/changes` | Body: `{comment}`; re-runs that stage with the comment |
| `POST` | `/films/{id}/changes/preview` | Body: the changed options; returns what re-runs and its cost |
| `POST` | `/films/{id}/changes/apply` | Applies a previewed change |
| `GET` | `/films/{id}/cost` | Range, estimate, used, cap |
| `GET` | `/films/{id}/files/{path}` | Serves images, clips and exports to the signed-in brand only |
| `GET` | `/films/{id}/downloads` | The final files, one per format |

## 12. UI

Two views of the same film ([brand-experience.md](brand-experience.md) is the spec for the first):

- **Brand view:** the form → story → moodboard → storyboard → cost → film. Each stop: what's being approved, options as cards, the cost badge, Approve / Ask for changes. A progress bar shows where the film is between stops ("checking shot 3 of 5").
- **Studio view** (for the team and the demo): the 32 steps with status dots, the live check log from SSE ("G3 face match 0.38 < 0.45 → shot-doctor: reference swap, attempt 2"), shot cards with clip, frames and verdicts, the decision log and the repair log.

## 13. Testing

- **Replay:** every adapter has a fake; `python -m backend.app --replay stargazing` runs the whole flow on the recorded test run, with no network or credits. CI runs it on every change.
- **Checks:** each CODE check has a pass and a fail fixture from the test run (the wrong ASHA portrait for S1, the "15 cm" torch for S21, the leaking prompts for SO2, shot 02's colour for G19).
- **Locked text:** a unit test mutates one character of a wardrobe phrase and expects the assembler to block.
- **Frontend:** component tests for every brand screen; one Playwright run through form → film in replay mode.
- **Real-provider smoke test:** one 4 s 480p shot (about $0.32), run by hand before a release.

## 14. Decisions closed

| Item | Decision |
|---|---|
| LLM provider | OpenAI by default; Anthropic as a config switch (§8.1) |
| Nano Banana Pro disabled on the API | Kling Image 4.0 edit and Qwen Image 3 edit (tested) |
| Cinema Studio (untested on the API) | Not used in v1; Seedance 2.0 makes every shot, including establishing shots |
| Character reference sheets (AI Cast untested) | Soul 2.0 master, other views as Kling edits of the master (tested, held the face) |
| Links for reference images | MVP: Higgsfield's own links and file upload; jobs deleted after delivery; private storage after the MVP (§8.3) |
| Reading a brand's website | Own reader by default; Firecrawl when a key is set (§8.4) |
| Music on the ElevenLabs free plan | ElevenLabs Music first; licensed-track suggestions when the plan refuses (§8.4) |
| Style prefix naming story objects | Not allowed: the prefix describes the light and look; story objects belong in shot prompts (check M11) |
| Concurrency | 3 parallel jobs by default, configurable; queue limits handled by `Retry-After` |
| Face library on a new machine | `pip install insightface onnxruntime opencv-python-headless`; model downloads on first run (tested) |

## 15. How the product proves the PRD

| PRD promise | Where it shows |
|---|---|
| **The AI never decides; the person chooses** | Concept cards: the brand picks; the decision log shows `author: person`. Socratic mode returns only questions |
| **Automate the craft, not the taste** | After the storyboard, reference images, prompts and checks run with nothing typed by the brand |
| **Decide once, then lock** | Lock icons on style prefix, wardrobe and product; the studio view highlights the locked text in each assembled prompt |
| **Gates before spend** | Generation stays greyed out until the cost stop is approved and every reference image is locked |
| **Everything in one place** | One app from form to downloads; every file in `films/<film>/` |
| **Consistent characters and product** | Studio log: a shot fails a face or label check, shot-doctor picks a repair, it regenerates and passes |
| **Output that isn't generic** | Our film beside a one-prompt video for the same brief |
| **Changes by intent** | Change a character: the preview lists only that character's images and shots, with the cost |
| **Low learning curve** | Two required fields; plain-language screens; no prompt ever typed by the brand |

## 16. Guardrails and fairness (added in M8)

| Guardrail | Where |
|---|---|
| Harmful ideas (impersonation or deepfakes, fake endorsements, harassment, ranking people by a trait, unproven health claims) are refused at the form with a plain reason | `backend/guardrails.py`, `POST /films` |
| A face upload needs the person's written consent (`face_consent`) | same |
| Fairness rule in every live prompt: no role, trait or outcome tied to gender, caste, religion, race, region, age or disability; say "unsure" rather than invent | `FAIRNESS_RULE`, `backend/live.py` |
| Counterfactual test: 8 casts, identical steps, verdicts, repairs, gates, cost and exports | `backend/tests/test_fairness.py` |
| A shot the provider refuses goes to the brand: retry later or leave it out (its slot goes to the end card) | `POST /films/{id}/shots/{beat}/leave-out` |
| Changes after approval: preview (what re-runs, cost), then apply; only the changed character's plates and shots re-run | `backend/changes.py`, `/changes/preview`, `/changes/apply` |
