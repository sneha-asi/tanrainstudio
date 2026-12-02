# TanRain Studio · RTY Buildathon #2

`roadtoycmu` · Team **Tanrain Studio** (Sneha Gupta, Tanisha Parhi) · Track **03 Video generation**

> **Live link:** _to be added_ · **Demo video:** _to be added_
> **Run it yourself in one command:** `./run.sh` → http://localhost:8000 (needs Python 3.11+, Node 20+, ffmpeg; no keys, no cost)

**In one line:** a harness that turns one line and a brand kit into a checked, on-brand film up to 60 s: the brand approves four times, the agent does the craft, and every step is checked against the last.

## Why it needs an agent (problem insight)

Brands and small studios can now make clips with video models, but a *film* needs one story, the same faces and product in every shot, a consistent look, and no surprise spend. Today a person (Tan, who runs the Tanrain AI film practice) does that glue work by hand across 32 steps and 22 skill playbooks: copying locked phrases into every prompt, checking faces and colours shot by shot, re-rolling failures, tracking credits. Our recorded end-to-end test showed exactly where it breaks: two different faces from one description, a "15 cm" label printed on a prop, fairy lights leaking into scenes before the story introduces them, a shot greyer than its storyboard, a provider refusal, credits running out mid-batch ([docs/test-run.md](docs/test-run.md)). Each of those is now a check and a repair in code.

## How the harness works

| Part | What it is here |
|---|---|
| **Model** | OpenAI by default, Anthropic by config (`LLM_PROVIDER`); each step's system prompt is its skill's `SKILL.md` from [`skills/`](skills/) |
| **Tools** | Higgsfield (Soul images, Kling edits, Seedance 2.0 video), ElevenLabs (voice, music), a website reader, ffmpeg (trim, colour-match LUTs, assembly, end card, reframes, loudness), colour and story-order measurement |
| **Loop** | The orchestrator walks the 32-step registry: run → check → repair → (approve) → lock. Failed BLOCK checks go to **ShotDoctor**, which reads `failure-taxonomy.md` and picks the cheapest repair rung (trim → colour match → image edit → reference swap → prompt repair → split → ask the person), max 3 tries |
| **Memory** | Everything is files in `films/<film>/`: `state.json` (rewritten atomically), SHA-256 locks, and append-only logs of verdicts, repairs, decisions, credits and provider job IDs. A restart resumes; a paid job is never paid twice (idempotency keys) |
| **Checks** | The 200+ pass/fail items in [`skills/director-eye/checks/`](skills/director-eye/checks/) are parsed at start-up; CODE items run in code (cue sheet, lengths, locked text word for word, story-order lint, ffprobe specs, colour ΔE, budget), TEXT/VISION items go to the model |
| **Guardrails** | Four brand approvals (story, moodboard, storyboard, cost); generation is impossible until the cost is approved and every plate is locked; budget cap and G0 balance check before every shot; locked text can't be paraphrased; harmful ideas are refused; face upload needs written consent; the AI never decides a creative choice: every pick is logged with the person as author |

## Run it

```bash
./run.sh
```

Open http://localhost:8000, click **Use the sample brand (Lumen & Co.)** → **Make my film**, and approve the four stops; switch to **Studio** to watch every step, check and repair live. Replay mode serves the recorded test film (real clips, real measurements; no keys, no cost). For development: `make setup && make dev` (http://localhost:5173), tests: `make test`, browser run: `node frontend/e2e/flow.mjs`.

**Live mode:** set `RUN_MODE=live`, `LLM_MODEL`, `OPENAI_API_KEY` (or `LLM_PROVIDER=anthropic` + `ANTHROPIC_API_KEY`), `HIGGSFIELD_API_KEY`, `ELEVENLABS_API_KEY` as environment variables ([`.env.example`](.env.example)). Never commit keys.

## Hosting the demo

The [public portfolio preview](https://tanrain-studio-portfolio.vercel.app) shows the pitch, featured film, client names, and studio deck. **Start Now** opens the same workspace with a browser replay of the recorded Stargazing checkpoints. Build that hosted mode with `VITE_PORTFOLIO_PREVIEW=true`. A deployment with `VITE_API_URL` uses the connected API.

Deploy `frontend/` as the Vercel project root and set `VITE_API_URL` to the HTTPS origin of the FastAPI service. Host FastAPI using the root `Dockerfile` on a service that supports a continuously running container with ffmpeg, Server-Sent Events and a mounted volume. Set `FILMS_DIR` to the mounted directory, keep one backend replica, and set `CORS_ORIGINS` to a JSON array containing the Vercel frontend origin. Use `RUN_MODE=replay` for the demo. Keep live deployments behind access control because the app exposes film files and generation routes.

For a private live run, pass service keys and `LLM_MODEL` as process environment variables. The form accepts ElevenLabs voice IDs by speaker and an optional instrumental music direction. Select Seedance before running the film if you want its generated shot audio. That choice enables audio generation in the same video request and uses the trimmed shot audio in the export. Obtain provider cost approval before starting a paid run.

## How we checked it for bias

- **Counterfactual test** ([`backend/tests/test_fairness.py`](backend/tests/test_fairness.py)): the same film is run with only the cast changed across 8 variants (gender, caste, religion, region, race, age, disability). The harness's steps, every check verdict, every repair, the gates, the cost and the exports must be identical, and they are. The harness's own logic never looks at who the people are.
- **Live prompts** carry a fairness rule: no role, trait or outcome tied to gender, caste, religion, race, region, age or disability; cast only from the brand's audience and story; say "unsure" instead of inventing ([`backend/guardrails.py`](backend/guardrails.py)).
- **Harm screen:** ideas asking for impersonation or deepfakes, fake endorsements, harassment, ranking people by skin colour, or unproven health claims are refused with a plain reason (tested). Likeness of real people is also a check on plates and final frames (S14, BC10).
- **Limits we know:** in replay the creative content is the recorded run, so the counterfactual test proves the harness is neutral, not the model. In live mode the model's output still needs the TEXT/VISION checks and a human look; a stereotype check item for the casting step is the next addition.

## What's real and what's replayed

The replay runs the actual orchestration, approvals, locks, measurable checks, colour-match repair, cut selection, audio mix and exports. It uses recorded model text, stills and clips. The wordless Stargazing fixture includes ambience and a music bed recorded with ElevenLabs. Live dialogue, audio planning and model judging were verified with mocked provider responses. The replay closes on a held frame of the recorded hilltop take. A new live film and generated payoff clip are pending.

## Built with

FastAPI, pydantic, httpx, OpenAI SDK, React + Vite + Tailwind, Vitest, Playwright, ffmpeg, numpy and Pillow; Higgsfield and ElevenLabs APIs. The harness code from milestone M1 onwards was written in this session with Claude Code (see the commit history and the build log in [`docs/build-plan.md`](docs/build-plan.md)); the skills, docs, M0 scaffold and recorded test run were imported from the team's `tanrain-studio` repo in the commits right after the start commit.

## Team

Sneha Gupta · Tanisha Parhi

---

AI filmmaking in one workspace: 22 Claude skills take a film from first idea to export, with a check at every step. Today it makes one-minute brand films from a one-line idea and a brand kit.

> Video models make clips. Films need structure and consistency. TanRain Studio turns one line and a brand kit into a one-minute film where every step is checked against the last, so it never drifts from the brand or the story.

## Start here

All docs, in reading order: [`docs/README.md`](docs/README.md).

| If you want to… | Read |
|---|---|
| See the whole process, step by step | [`docs/pipeline.md`](docs/pipeline.md) |
| Find the skill for a job | [`skills/README.md`](skills/README.md) |
| Understand the project and how it's built | [`CLAUDE.md`](CLAUDE.md), [`docs/build-plan.md`](docs/build-plan.md) |
| See the idea in one page | [`docs/one-pager.md`](docs/one-pager.md) |
| See what a brand sees: the form, every option, the four approval screens | [`docs/brand-experience.md`](docs/brand-experience.md) |
| Read the product requirements | [`docs/prd.md`](docs/prd.md) |
| See how the software is built | [`docs/lld.md`](docs/lld.md) |
| See every file and what's in it | [`docs/repo-map.md`](docs/repo-map.md) |
| See why things are structured this way | [`docs/decisions.md`](docs/decisions.md) |
| See what the end-to-end test proved, what failed and what changed | [`docs/test-run.md`](docs/test-run.md) |

## Layout

```
tanrain-studio/
├── CLAUDE.md          project context for Claude Code: who, why, what to build
├── docs/
│   ├── pipeline.md    the 32 steps, approvals, gates, artifacts, ownership
│   ├── one-pager.md   the idea in one page
│   ├── brand-experience.md  what the brand sees: form, options, approvals
│   ├── prd.md         product requirements
│   ├── lld.md         low-level design of the harness software
│   ├── pricing.md     credits used + 10%
│   ├── build-plan.md  how the code gets written, milestone by milestone
│   ├── decisions.md   structural decisions
│   ├── test-run.md    the end-to-end pipeline test: results, failures, lessons
│   └── repo-map.md    every file and what's in it
├── backend/           Python FastAPI harness (milestones in docs/build-plan.md)
├── frontend/          React app: brand view and studio view
├── fixtures/replay/   the recorded test run, for building and demos at no cost
├── skills/            one folder per skill: SKILL.md + references/ (+ templates/, tools/, checks/)
└── .claude/skills →   link to skills/, so Claude Code loads every skill in this repo
```

## The pipeline in one line

**Brief** (1–3) → **Story** (4–6) → **Timing** (7–9) → **Look + storyboard** (10–13) → **Characters + product** (14–17) → **Reference images** (18–20) → **Shots + brand safety** (21–26) → **Generate** (27) → **Finish** (28–30) → **Release** (31–32, optional)

Every arrow is a check, and the user approves four times: the concept, the script, the look and storyboard, and the go-ahead with the credit estimate.

## Run it

```bash
make setup
```

```bash
make dev
```

Then open http://localhost:5173. It starts in replay mode (no cost). Tests: `make test`.

## Rules

- **The AI never decides; the person always chooses.** In Assisted mode (default) the skills draft options; in Socratic mode they only ask. Every decision is logged with the person as author. Brand facts are never invented.
- **Locked text is pasted word for word:** style prefix, wardrobe phrases, voice prompts, identity descriptors. See [`skills/prompt-foundations/references/locked-text.md`](skills/prompt-foundations/references/locked-text.md).
- **One fact, one place.** Each kind of knowledge has one owner skill; the others link to it. The owner table is at the end of [`docs/pipeline.md`](docs/pipeline.md#who-owns-what).
- **This repo is public**, as the buildathon requires.
