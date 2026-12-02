# Build plan

How the harness gets coded: in what order, what each milestone delivers, how we know it's done. The design is in [`lld.md`](lld.md); what the brand sees is in [`brand-experience.md`](brand-experience.md).

## How we work

| Rule | Why |
|---|---|
| **Replay first.** Every milestone runs on the recorded test run (`fixtures/replay/stargazing/`) before any real provider is called | Build and demo at no cost; real calls only for the smoke test |
| **The repo's skills and checks are the source of truth.** The code loads `SKILL.md` files and parses the check tables; it never copies their content into code | Changing a skill or a check changes the harness without a code edit |
| **Commit by commit, straight to `main`.** Each milestone is built in small commits, each pushed as soon as its tests pass; never one big push at the end. The milestone's last commit updates this file's status and build log | `main` always has the latest work; a zip of `main` is always complete |
| **Docs move with the code.** Any commit that changes the design also updates the doc that owns it (`lld.md`, this plan, or the skill) in the same commit | The docs never fall behind |
| **Nothing creative is hard-coded.** Defaults come from `brand-experience.md`; every creative choice is the brand's | The AI never decides |
| **Keys only in environment variables**, added through the environment's secure form, never pasted in chat or committed | Security |
| **Every paid call** goes through the cost module: estimate first, balance check, job ID saved on acceptance | No surprise spend, no double payment |

**Who does what:** Claude Code writes the code and tests, milestone after milestone, without stopping between them unless something is blocked. You test the first complete version. Tan reviews creative output.

## Milestones

| # | Milestone | Delivers | Done when | Keys needed | Status |
|---|---|---|---|---|---|
| **M0** | Foundations | `backend/` (FastAPI) and `frontend/` (React + Vite + Tailwind) scaffolds; `config.py`, `.env.example`; CI running pytest and Vitest; the test run exported to `fixtures/replay/stargazing/` (clips re-encoded small) | `make dev` starts both; CI green; replay fixtures load | — | **Done** |
| **M1** | Engine skeleton | `store`, `state.json`, `registry` (32 steps as data), `events` + SSE, `orchestrator` with gates, locks and resume; replay adapter; **studio view** listing the steps with live status | A replay run moves every step waiting → locked on screen, survives a restart | — | **Done** |
| **M2** | Form and story | **Brand form** (2 required fields + every option with its default); website reader; LLM provider interface (OpenAI, Anthropic switch); skills loader; steps 1–6 (replay starts from the sample brand form `fixtures/replay/stargazing/brand/form.json`); the **story stop** (concept cards, script, approve / ask for changes); decision log | A one-liner and a website produce 3 concepts and a script; the pick is logged as the brand's; Socratic mode returns only questions | `OPENAI_API_KEY` | **Done** |
| **M3** | Look | Steps 10–13: moodboard looks, style prefix (with check M11), storyboard stills; colour targets; the **moodboard** and **storyboard stops** | Two looks and a storyboard show in the app; approving locks the style prefix | — (replay images) | **Done** |
| **M4** | Characters and checks | Steps 14–20: character, wardrobe, acting, product, reference images (brand photos through Higgsfield's file upload); **check engine** (parses the check tables; CODE items wrap the tested tools; VISION and TEXT through the LLM); plate repairs through shot-doctor | The wrong-face, stray-text and early-light fixtures fail exactly the right checks, and the repair chosen matches the repair library | — | **Done** |
| **M5** | Shot plan and cost | Steps 21–26: shot plan, PromptAssembler with locked-text and story-order checks, brand safety and disclaimers; **cost module** (range → estimate → maximum) and the **cost stop** | Changing one character of a locked phrase blocks the step; the cost screen shows range, estimate and maximum; approving unlocks generation | — | **Done** |
| **M6** | Generate, check, repair | Step 27: Higgsfield adapter (estimate, submit, poll, download, delete), references by Higgsfield links, parallel shots, shot checks, **ShotDoctor** repair loop, G0 balance check; live check log in the studio view | Replay shows a shot failing, being repaired and passing; one real 4 s 480p smoke test passes end to end | `HIGGSFIELD_API_KEY` | **Done in replay**; real smoke test needs the key |
| **M7** | Sound and finish | Steps 28–30: voices, music (ElevenLabs Music or licensed suggestions), radio cut; colour matching, assembly to the cue sheet, captions, end card, disclaimer placement, every aspect ratio and cut-down, loudness; final-cut checks and the stranger test; the **film screen** with downloads | A replay run ends with downloadable files in every chosen format, all final checks green | `ELEVENLABS_API_KEY` | **Done** |
| **M8** | Changes and polish | Change preview and apply (what re-runs, its cost); budget cap; error and empty states; plain-language step descriptions; full Playwright run form → film | A character change re-runs only that character's images and shots, with the cost shown first; the full run passes in CI | — | **Done** |

**First real film:** after M8, one complete brand film with real providers. Its results are recorded the same way as [`test-run.md`](test-run.md), and any new failure becomes a check or a repair-library entry.

## Starting or continuing the build

**To start** in a session on this repo, say:

> Read CLAUDE.md and docs/build-plan.md. Build the milestones that aren't done yet, in order, in replay mode, with tests. Commit and push to main commit by commit as each piece passes its tests, and update the status and build log in docs/build-plan.md at the end of each milestone. Don't stop between milestones unless something is blocked. When the first version is complete, tell me how to run it and what's left to test with real keys.

**To continue** after a session ends partway, say: "continue the build plan". The status column and build log below show where it stopped; nothing is lost, because every passing piece is already pushed.

**Keys:**
- **None are needed to build.** Everything runs on the recorded test film in replay mode.
- **For real tests** the harness needs an OpenAI key plus the name of the model it should use (`LLM_MODEL`), a Higgsfield key and an ElevenLabs key.
- **Where keys go:** the process environment, populated through the environment’s secret settings. Never in files, chat, code or commits.
- **A new cloud environment needs its keys added again.** Keys belong to an environment, not to the repo.
- **Use fresh keys.** Any key that was ever pasted into a chat is replaced with a new one before real tests.

**First real test**, after the first complete version: one 4 s 480p shot (about $0.32), then one full film, recorded like [`test-run.md`](test-run.md).

## Build log

One line per milestone, added in the milestone's last commit.

| Milestone | Date | Last commit | What was built | Tests |
|---|---|---|---|---|
| M0 | 2 Dec 2026 | initial import | Backend (FastAPI, settings, replay routes), frontend (React shell), replay fixtures, Makefile, CI | Backend 4/4, frontend 2/2, build passes |
| M1 | 2 Dec 2026 | this commit | store (atomic writes, JSONL, file-by-file locks), events + SSE, registry (steps 1–30 as data), orchestrator (gates, lock check, approvals, resume), replay adapter; studio view with step list and live log | Backend 12/12, frontend 2/2, build passes |
| M2 | 2 Dec 2026 | this commit | Brand form (2 required fields, every option with its default, validated), website reader, LLM provider interface (OpenAI, Anthropic) with the Socratic/Assisted mode guard, skills loader, steps 1–6 in replay, story stop (concept cards, script, approve / ask for changes), decision log | Backend 21/21, frontend 4/4, build passes |
| M3 | 2 Dec 2026 | this commit | Steps 10–13 in replay; check engine (parses the check tables); M11 catches the recorded prefix naming the fairy lights and the brand decides (fix / as written); moodboard and storyboard stops; colour targets measured from the approved frames | Backend 30/30 (with M4–M7) |
| M4 | 2 Dec 2026 | this commit | Steps 14–20; plate checks from the recorded run (wrong face S1, '15 cm' stray text S21, early lights SO3); ShotDoctor reads failure-taxonomy.md and picks the rung (reference swap, image edit, …); repairs.jsonl | Backend 30/30 |
| M5 | 2 Dec 2026 | this commit | PromptAssembler (locked prefix and wardrobe word for word, B7/B8; SO2 lint on the assembled prompts); brand safety (BC6, BC7); cost module with prices from tool-stack (range, estimate $5.21 = recorded run, maximum); cost stop gates generation | Backend 30/30 |
| M6 | 2 Dec 2026 | this commit | Step 27 in replay: parallel shots under a semaphore, G0 budget check, jobs.jsonl with idempotency keys, G1/G2 by ffprobe, recorded vision verdicts, G19 measured against targets; 02-01 colour fail → colour match (real LUT via ffmpeg) → pass; 05-01 provider refusal → the brand decides. Real 4 s 480p smoke test not run (no key in this session) | Backend 30/30 |
| M7 | 2 Dec 2026 | this commit | Steps 29–30: assembly to the cue sheet with trims, end card (CTA + disclaimer), 16:9 and 9:16 exports, thumbnail, loudness pass when there is a mix; F1/F2/F11 checks; downloads. Replay film is silent: the test run recorded no music | Backend 30/30 |
| M8 | 2 Dec 2026 | this commit | Change preview and apply (a character change re-runs only that character's plates and shots, cost shown first; the ASHA-only shot keeps its clip); budget cap enforced before every shot; guardrails (harmful ideas refused with a reason, face upload needs consent, fairness rule in live prompts) and a counterfactual bias test over 8 casts; Playwright run form → film | Backend 43/43, frontend 6/6, e2e passes, build passes |
| Live audio wiring | 2 Dec 2026 | this commit | Guide and final dialogue, cue-sheet assembly, optional instrumental music, and Seedance shot-audio selection. No paid provider calls. | Mocked ElevenLabs HTTP, mock OpenAI TEXT and VISION, and ffmpeg audio exports |
| Sound + cuts | 2 Dec 2026 | this commit | Sound from the cue sheet with ElevenLabs (5 ambiences + 2 music-bed sections via sound-generation; Music API is paid-only), mixed against the real cut times (J-cuts, −14 LUFS); cut types per cut (hard / short dissolve on jump-cut risk / dissolve on location change / fade to end card), trims capped so slots never shrink; checks F17–F20; skill refs `video-making/references/cutting-and-continuity.md`, `sound-designer/references/elevenlabs-sound.md` | Backend all green |

## Order inside each milestone

1. Read the skills and checks the milestone touches.
2. Write the schemas (pydantic and TypeScript) first.
3. Backend with tests against the replay fixtures.
4. Frontend screens against the real API in replay mode.
5. Run the milestone's "done when" test; push; update the status column and the build log.

## Definition of done (every milestone)

- Tests pass in CI; no secret in code, logs or the browser.
- Every new step writes its artifacts and verdicts in the documented formats.
- The brand view uses plain language: no prompts, model names or check IDs.
- Docs updated if the design changed (`lld.md`, this plan, or the skill that owns it).
