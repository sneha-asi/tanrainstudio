# Edit and variation models

Facts only. Edit prompt templates and the step-by-step fix lane: [lira-image-prompts/references/fix-lane.md](../../lira-image-prompts/references/fix-lane.md).

## The order (fixed)

**In the harness (API):** Nano Banana Pro is disabled on the Higgsfield API, and Seedream 4.5 and GPT Image 2 aren't on it, so the harness uses **Kling Image 4.0 edit** (keeps the original, exact text; tested) for edits, props and the product, and **Qwen Image 3 edit** for fast variations. A rebuild is a regeneration. The order below is Tan's manual lane in the Higgsfield web app.

An edit is post-processing of an **existing original**. The original is the base; change the minimum.

1. **Nano Banana Pro (NBP)** — every edit starts here.
2. **Seedream 4.5** — texture cleanup only.
3. **GPT Image 2** — last resort, for the smallest local fix NBP couldn't take.

If a frame needs rebuilding rather than fixing (wrong face, wrong look, wrong composition), it isn't an edit. Regenerate it in the original Soul model.

## Summary

| Model | Roles | Resolution | Aspect ratios | References | Character |
|---|---|---|---|---|---|
| **Nano Banana Pro** | 1. First stop for every edit. 2. Variations of characters, locations and props. 3. Props and prop edits. | 1k / 2k / 4k | All standard, plus 21:9, 4:5, 5:4 | Up to 14 images | Changes the minimum; preserves everything else closely |
| **Seedream 4.5** | Reviving sloppy AI textures in a finished frame: skin pores, fabric weave, surface dirt | Basic up to 4K; high up to ~6K | — | Multi-reference | Texture pass only. Does not do point edits |
| **GPT Image 2** | 1. Last-resort micro-edit of one small element. 2. Location view changes (reverse angle, new camera position). 3. Product-style props with exact typography | 1k / 2k / 4k; quality low / medium / high | — | — | "Dirty" across the whole frame (touches everything) but excellent locally |

## Nano Banana Pro

- **Conversational editing:** understands natural-language instructions and adjusts lighting and reflections to match the change by itself.
- **Best in-frame text rendering** of the stack: give exact copy in quotes with font, weight and colour.
- **View changes are its weak spot.** It scrambles geometry unless the new arrangement is spelled out object by object ("In the main view the sofa is on the right; in this reverse view the sofa is on the LEFT"). Route view changes to GPT Image 2 by default.
- **Variations:** The stack uses NBP for variations of locations, characters and props from a locked plate.

## Seedream 4.5

- **Only role:** texture revival. Its prompt names the surfaces to revive and locks composition, identity, light and grade.
- **Never hand it a point edit** (move this, remove that, change this colour). It doesn't do them reliably.

## GPT Image 2

- Touches the whole image even when asked for a small change, so the change must be as small as possible and the PRESERVE list as exhaustive as possible.
- Handles reverse angles and new viewpoints of a location well: the default route for view changes.
- Strong typography: an alternative for props that carry exact printed text.

## Attempt cap

Three attempts per plate across the whole lane, then the plate is flagged for Tan (see [director-eye/checks/plates.md](../../director-eye/checks/plates.md)).
