# Test run: pipeline end to end (2 Dec 2026)

A real run of the pipeline on a made-up story, to test the process, the checks and the repair loop before building the harness. The story was only a test case. Film files live in `films/stargazing-friends/` (not in git).

## The test case

| Item | Value |
|---|---|
| One-liner | Two friends go stargazing; a sweet story about their friendship |
| Settings | Assisted mode · 30 s · 16:9 · English · wordless · no brand · deliverables off |
| Concept chosen | "Brave in the Dark": the nervous friend's torch dies; the prepared friend's fairy lights; lights off, stars, hands meet |
| Approvals given by the person | A concept · B script · C look (Look A) and wardrobe · D go-ahead at 720p |

## What was tested

| Steps | Stage | Status | Result |
|---|---|---|---|
| 1–3 | Brief, concepts | Tested | 3 concepts, one picked; decision logged as the person's |
| 4–6 | Story, script, timing | Tested | 5 beats, 30 s cue sheet; story checks ST1–ST10 passed |
| 7–9 | Voice-only cut | Skipped | Wordless film; timing came from the cue sheet |
| 10–13 | Look and storyboard | Tested | 2 looks × 5 frames ($0.04); checks caught early props and a wrong torch |
| 14–16 | Characters, wardrobe, acting | Tested | Locked phrases; a wardrobe gap (no trousers) found later and fixed by the person |
| 17 | Product | Skipped | No product |
| 18–20 | Reference images | Tested | 7 images; 3 failed; all fixed within 3 attempts |
| 21–26 | Shot plan, cost | Tested | 5 prompts, locked text verified word for word; exact estimate from the free price check |
| 27 | Generate and check | Partly | 4 of 5 shots generated and checked; 1 blocked by the provider |
| 28–29 | Final voices, music, sound | **Not tested** | — |
| 30 | Colour, assembly, captions, exports | Partly | Colour match tested on one shot; assembly, captions, end card and 9:16 not tested |
| — | Final-cut checks, stranger test | **Not tested** | — |

## Spend

| Item | Cost |
|---|---|
| Storyboard, reference images, fixes | $0.34 |
| Shots 02, 03, 04 (720p) | $3.12 |
| Shot 01 (720p) | $1.04 |
| Shot 05 | $0 (blocked, not charged) |
| Two shots refused for low balance | $0 (not charged) |
| **Total** | **$4.50** |

## What failed, how it was caught, what fixed it

| # | Failure | Caught by | Fix | Attempts |
|---|---|---|---|---|
| 1 | Fairy lights in frames before their beat | Vision check (storyboard, location plates); later `story_order_lint.py` found the cause: the locked style prefix names them | Image edit removed them from plates; prefix change is the person's decision (open) | 3 |
| 2 | Two portraits of one character were two different women | Face match: 0.05 vs 0.5 threshold | Keep one master; make other views as edits of it (0.59) | 2 |
| 3 | Torch looked like a canister, then had "15 cm" printed on it | Vision check, then text detector | Describe shape, not name; no numbers in image prompts; image edit removed text | 3 |
| 4 | Character wardrobe named no trousers | Vision check on a reference image | Person added "dark-grey hiking trousers" | — |
| 5 | Credits ran out mid-batch | Provider error | Balance check before every batch (G0) | — |
| 6 | Interrupted run left no job IDs | Manual check | Job ID saved to disk the moment a job is accepted | — |
| 7 | Shot 02 greyer than its approved frame | Colour check: ΔE 7.8 | Colour-match LUT: ΔE 3.2 (free) | 1 |
| 8 | Lights around one friend instead of both | Vision check (beat contract) | Not repaired (WARN); lesson: one action per sentence, state the end state | — |
| 9 | Shot 05 blocked: "potential copyright restrictions" | Provider status `nsfw` (not charged) | Not retried; see lessons | — |
| 10 | Face tool scored a hidden character against the wrong face | Reading the tool's output against the frames | Faces assigned to the best-matching character; tiny faces skipped; fewer than 2 faces = no verdict | — |

## Check results on the generated shots

| Shot | Face (G3) | Stray text (G18) | Colour vs target (G19) | Vision notes |
|---|---|---|---|---|
| 01-01 path at dusk | NOOR 0.61 pass · ASHA too small to judge (sent to vision) | pass | ΔE 0.8 pass | Faint warm dots in the trees (story-order leak, WARN) |
| 02-01 torch dies | ASHA 0.54 pass | pass | ΔE 7.8 → 3.2 after match | Small smear in the first 0.5 s: trim |
| 03-01 fairy lights | ASHA 0.47, NOOR 0.61 pass | pass | ΔE 2.7 pass | Lights around one friend; trousers khaki not grey (WARN) |
| 04-01 lights off, stars | ASHA 0.49, NOOR 0.66 pass | pass | ΔE 7.9 pass | Strongest shot |
| 05-01 hands, shooting star | — | — | — | Blocked by the provider |

Cut 03 → 04 jumps ΔE 11.7: a planned light change (path to hilltop, lights to stars).

## Lessons → changes made in the repo

| Lesson | Change |
|---|---|
| Locked text can cause a story leak in every shot | Story-order checks and lint (`director-eye/checks/story-order.md`, `tools/story_order_lint.py`) |
| Retrying blindly wastes money | `shot-doctor`: root cause first, cheapest repair first, repair library |
| Shots come out in different colours | `colourist`: per-beat targets, matching LUTs |
| Face threshold on the single worst frame fails good shots | G3: median plus floor; faces assigned per character; tiny faces skipped |
| Budget and interrupted runs | G0 balance check; job IDs saved before polling |
| Provider content filters can block a shot | Logged as its own failure class (below) |

## Closed after this run

| Item | Decision |
|---|---|
| Style prefixes naming story objects | Not allowed; check M11 ([decisions](decisions.md)) |
| Shot 05 blocked as a copyright risk | A failure class in shot-doctor with its repair (change the composition, check references); the first real film tests it |
| Sound, music, assembly, captions, end card, 9:16 and final-cut checks | Built and tested in milestone M7 of the [build plan](build-plan.md), first in replay, then in the first real film |


## Payoff repair prepared

Shot 05-01 still uses the recorded provider refusal in replay. The proposed repair keeps the script action, locked style prefix and wardrobe text, and changes the camera to a low, side-on view at blanket height. The local reference review found two Asha plates, one Noor plate, and the hilltop with no visible wordmarks. The reviewed files still need confirmed public URLs before a provider request.

The repair script assembles the prompt locally and supports a free estimate. The live price response, paid retry, status payload, and shot checks are pending.


The merged replay passed the browser flow from brief through exports. F18 measured 30.042 s (16:9) and 30.000 s (9:16). F19 confirmed seven recorded sound assets in the mix. F20 still reports the 05-01 story gap.

The interactive demo now renders the approved 05-01 storyboard still in its payoff slot and reserves time for the end card. Studio identifies the shot as a storyboard preview. A generated motion version remains a separate live repair.

The revised sample edit plays a continuous retime of the first recorded take across beats 01-01 and 02-01. The torch-out cue remains in the soundtrack. The ending now holds a frame of the same cast from the recorded hilltop clip. The sample shop card names Lumen & Co. and uses the fictional address `lumen.example`.

The shareable cut dissolves the recorded hilltop frame into a dimmed version of the same composition. The only card copy is “Lumen and Co.” and “Light up the little moments.”
