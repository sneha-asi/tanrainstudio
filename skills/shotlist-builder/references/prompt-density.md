# Prompt density

How to group shot rows into prompts. One prompt is one generation: at most 15 seconds (model limits: [`../../tool-stack/references/video-models.md`](../../tool-stack/references/video-models.md)).

## There's no fixed ratio

In Tan's production shotlists the average was about one prompt per 4–5 shot rows, but it varied widely by scene:

| Scene type | Rows → prompts | Why |
|---|---|---|
| Dense beat-by-beat scene (arrival, search, discovery) | 7 → 5 | Five camera setups, five focal lengths, five emotional micro-beats: each earns its own prompt. |
| One continuous emotional collapse | 3 → 1 | Same place, same character, one unbroken feeling: don't fragment grief. |
| Action coverage | 42 → ~9 | Typical action density. |

Decide per scene.

## Group rows into one prompt when ALL are true

1. Same **characters** in frame.
2. Same **location** (or the same part of it).
3. One continuous **emotional and temporal unit**: no time skip, no major mood pivot.
4. The rows' cue-sheet durations add up to **15 seconds or less**.
5. The combined prompt stays under the practical limit (~2500 characters for a Chinese prompt).

## Split into separate prompts when ANY fires

1. A **hard cut between locations** (apartment → flashback).
2. A **character enters or exits**, changing the handle list.
3. A **lens or framing change** that needs its own setup (wide establish → tight insert).
4. A **performance arc** that needs its own envelope (a reaction that builds over seven beats gets its own prompt; don't bundle it with action).
5. An **insert or cutaway** to a prop or screen (its own ECU prompt).

## Multi-shot or one-shot

A prompt can contain internal cuts (`【镜头1】 / 【镜头2】`, or "Shot 1 / Shot 2" in English) when they share location and characters. Syntax: [`../../seedance-2-pro-director/references/chinese-prompt-patterns.md`](../../seedance-2-pro-director/references/chinese-prompt-patterns.md).

| Use multi-shot for | Use one-shot for |
|---|---|
| 2–3 fast cuts inside one continuous moment (wide establish → tight reaction → low-angle finish) | One continuous performance with one camera move (a slow dolly across a bridge) |
| A montage that's tonally one unit (sliding across photos, landing on one, a hand reaching in) | Anything whose emotional weight must land without a cut |

The internal cuts' durations add up to the prompt's duration, and each internal cut still maps to its shot row and `beat_id`.

## When in doubt

More prompts, shorter envelopes. The model handles tight prompts better than overloaded ones, and prompts can always run in sequence.

## Tags

Each prompt gets a short bracketed tag for its HTML header, saying what it shows at a glance, using the [plan codes](plan-types.md):

- `[MS-CU · door opens + boots cross threshold]`
- `[ECU · photo slides + hand takes it]`
- `[CU · face + turn]`
- `[WS → MCU · spatial establish + reaction]`
- `[Multi-shot · 3 reactions + dialogue]`
