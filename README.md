# TanRain Studio · RTY Buildathon #2

`roadtoycmu` · Team **Tanrain Studio** (Sneha Gupta, Tanisha Parhi) · Track **03 Video generation**

> Live link and demo video: added here before 7:00 PM.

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
- **This repo is private.** It holds Tan's method. Keep it that way.
