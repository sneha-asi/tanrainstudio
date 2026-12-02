# TanRain Studio — AI filmmaking

**One workspace that takes a film from first idea to final export, with every step run by a skill that knows the craft and checked against the step before it. Today it makes one-minute brand films; the same pipeline scales to longer films.**

## The problem

- **Video models make clips, not films.** A prompt in, a plausible clip out: no story structure, no point of view.
- **Nothing holds together.** Each shot is generated alone, so faces, the product, clothes and colour drift from cut to cut.
- **A dozen disconnected tools.** Script, boards, character design, image and video generation, sound and edit each live somewhere else. Higgsfield and similar tools do one part well; nothing runs the whole process.
- **The craft is locked away.** Filmmakers know story but not prompt engineering; marketers know the brand but neither.

## What we built

Think of it as Claude Code for brand films: the brand says what it wants, and the harness does the work step by step, checking itself, and stops only for the brand's four approvals (story, moodboard, storyboard, cost).

Not a new model: a **harness** around existing ones (Higgsfield: Soul 2.0, Soul Cinema, Kling Image 4.0 edit, Seedance 2.0; ElevenLabs for voice and music). Twenty-two skills each own one part of real film craft, a 32-step pipeline runs them in order, and **every step is checked** before the next can start.

| Stage | What happens | The person |
|---|---|---|
| **Brief** | A one-line idea and the brand kit become a full brief; research finds what's working; 2–3 story concepts are drafted | Picks a concept |
| **Story** | A structured script where every scene changes something | — |
| **Timing** | A voice-only cut fixes how long every shot is | Approves the script |
| **Look** | Moodboard, locked style description, storyboard | Approves look and storyboard |
| **Characters and product** | Arc, wardrobe, acting and voice, the product, all locked as text | — |
| **Reference images** | Every face, outfit, location and the product, locked before any video | — |
| **Shots** | Each shot planned with its references, positions and camera; brand safety and credit estimate | Says go |
| **Generate** | Each shot generated, checked, repaired and retried (max 3) | Only if a shot can't pass |
| **Finish** | Final voices and sound, assembly; hook, captions, end card and extra aspect ratios if wanted | Final creative pass |

Full detail: [`pipeline.md`](pipeline.md).

## Why the result holds together

- **Decide once, then lock.** The style, each character, each outfit and the product are described once and pasted word for word into every prompt.
- **References before video.** No shot is generated until every face, outfit, location and the product has a locked reference image.
- **Timing before picture.** Shot lengths come from the voice-only cut, so the edit serves the story.
- **Checked in code where possible.** Face similarity, product and label legibility, shot lengths and file specs; look and performance by a vision model.
- **Targeted repair.** A failed shot has its prompt fixed where it failed, then regenerates.

## The person stays the author

**The AI never decides; the person always chooses.**
- **Assisted** (default): the skill drafts 2–3 options; the person picks or edits.
- **Socratic**: the skill only asks questions; the person writes every creative answer.
- **Automated**: craft steps with known rules run on their own, always followed by a check.

Every creative decision is logged with the person as its author.

## What the person gives

| Required | Optional (defaults apply) |
|---|---|
| A one-line idea | Length (brand films: up to 60 s) |
| The brand kit (logo, colours, fonts, tone) | Aspect ratios, hook, captions, end card, disclaimers, things to avoid |

## Pricing

**Credits used + 10%**, estimated and approved before any video is generated. Details: [`pricing.md`](pricing.md).

## Demo

One-line idea + brand kit → story approved → moodboard and storyboard approved → cost approved → 1 character, 1 location and the product locked → 3 shots generated with a **live check loop** (one fails, its prompt is repaired, it regenerates) → sound, captions and end card → exported in 16:9 and 9:16. Then change the outfit and watch only the affected shots regenerate.

## The pitch

> Video models make clips. Films need structure and consistency. TanRain Studio turns one line and a brand kit into a one-minute film where every step is checked against the last, so it never drifts from the brand or the story.
