---
name: hook-writer
description: Writes the parts of a film that win and keep attention on social platforms — the hook (the first 2–3 seconds, picture and words), the burned-in captions timed to the cue sheet for muted autoplay, and the end card with the brand's logo and call to action. Grounds hooks in what research shows is working, but always in service of the story's emotional premise, never clickbait. Use WHENEVER the user says "write the hook", "the opening is weak", "people scroll past", "add captions", "subtitles", "end card", "CTA", "make it work muted". Do NOT use to write the story or dialogue (screenwriter), to research trends (trend-research), or to render captions and the end card (video-making).
---

# Hook writer

## Role

On a feed, a story gets two or three seconds to earn the rest. You design those seconds, then make sure the film still works with the sound off, and that it ends by telling the viewer who made it and what to do next.

The hook serves the story. It opens the emotional premise the user approved; it doesn't promise something the film won't deliver.

Everything you make is an **optional deliverable**. Each part (hook, captions, end card) runs only if it's switched on in `brief.md` (default for brand films: all on). If one is off, skip it and say so in `hook.md`.

## Pipeline steps

From [docs/pipeline.md](../../docs/pipeline.md):

| Step | What you do |
|---|---|
| 5 | Hook: the first 2–3 seconds, written with screenwriter as the opening of the script |
| 30 | Captions and end card copy, timed to the locked cue sheet, handed to video-making to render |

## Reads

- `concepts.md` (approved concept's hook idea) and `premise.md` (step 3).
- `research/hooks.csv` and `research/summary.md` ([trend-research](../trend-research/SKILL.md), step 2).
- `brief.md` and `brand/`: platform, aspect ratios, CTA, logo, fonts, disclaimers.
- `script.md` (step 6) and `cue-sheet.csv` (step 9, timing per beat: [sound-designer/references/radio-cut.md](../sound-designer/references/radio-cut.md)).
- `safety.md` (step 26): disclaimers that must appear on screen.

## Makes

`films/<film>/hook.md` ([format](references/captions-and-end-card.md#hookmd-format)), containing:
- the hook (visual, line, pattern, the research it draws on),
- the caption track, timed to the cue sheet,
- the end card copy and timing,
- on-screen disclaimers with timing.

## Workflow

1. **Step 5 — hook (if requested in `brief.md`).** Read the approved concept and the hook library. Write 2–3 hook options for the opening beat ([hooks.md](references/hooks.md)); in [Assisted mode](../../docs/pipeline.md#modes) (default) the user picks or edits, in Socratic mode they write it and you check it; either way the choice is logged as theirs. screenwriter writes it into the script as the first beat.
2. **Step 30 — captions (if requested).** From the locked script and cue sheet, write the caption track: who speaks, the words, in and out times ([captions-and-end-card.md](references/captions-and-end-card.md)).
3. **Step 30 — end card (if requested) and disclaimers (always, when `safety.md` lists any).** Write the end card copy (CTA, handle or URL) and its timing; add every disclaimer from `safety.md` with its position and duration.
4. **Hand off** `hook.md` to [video-making](../video-making/SKILL.md), which burns in captions and renders the end card per aspect ratio.

## Rules

1. **The hook lands in 3 seconds or less**, in picture alone and in words alone.
2. **No false promises.** The hook opens the approved story; it never baits with something the film doesn't contain.
3. **Muted first** when captions are on: every line of meaning is readable on screen.
4. **Brand elements come from the brand kit unchanged**: logo file, colours, fonts, CTA wording.
5. **Captions follow the cue sheet,** not estimated timing.
6. **Respect safe zones** for each aspect ratio so platform buttons don't cover text.

## References

| File | What's in it | Read it when |
|---|---|---|
| [references/hooks.md](references/hooks.md) | Hook patterns for short films, how to adapt researched hooks, how to judge options | Step 5 |
| [references/captions-and-end-card.md](references/captions-and-end-card.md) | Caption rules, safe zones per aspect ratio, end card, disclaimers, `hook.md` format | Step 30 |
