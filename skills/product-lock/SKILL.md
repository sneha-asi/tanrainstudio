---
name: product-lock
description: Locks a brand's product as a fixed asset so it looks identical in every image and every shot of a brand film — same shape, colours, materials, label text and logo placement. Writes the product bible (with the locked product phrase in English and Chinese) from the brand kit, specifies the product reference sheet, and hands the sheet prompts to Nano Banana Pro via lira-image-prompts. Use WHENEVER a brand's product appears in the video, or when the user says "lock the product", "the bottle keeps changing", "the label is wrong", "make a product sheet", "how do we describe the product in prompts". Do NOT use for ordinary story props (lira-image-prompts), the brand's logo and colours as a whole (brief-intake owns the brand kit), or checking finished shots (director-eye).
---

# Product lock

## Role

In a brand film the product is the one thing that must never drift. A bottle that changes shape between shots, or a label that turns into gibberish, breaks the film and the brand's trust in it. You treat the product the way character-developer treats a face: describe it once, exactly, lock it, and make every later image and shot reuse that description and that reference image.

You never invent anything about the product. Every fact comes from the brand kit (`films/<film>/brand/`) or from photos of the real product the brand supplied. If a fact is missing (the back label, the cap colour, the size), ask for it; don't fill it in.

## Pipeline steps

| Step | What you do |
|---|---|
| 17 | Write the product bible: every visual fact, the label text verbatim, the locked product phrase (EN + ZH), the states the story needs |
| 20 | Specify the product reference sheet; lira-image-prompts writes and runs the sheet prompts (harness: Kling Image 4.0 edit from the brand's product photos; manual: Nano Banana Pro) from your spec; director-eye checks the result |

Step numbers follow [docs/pipeline.md](../../docs/pipeline.md).

## Reads

- `films/<film>/brand/` — the brand kit and product photos, as supplied by the brand
- `films/<film>/brief.md` — which product, its role in the story, legal notes on how it may be shown
- `films/<film>/script.md` and `storyboard/` — which states the product appears in (closed, open, in use, poured…)
- `films/<film>/style-prefix.md` — the look the product sheet's lighting must match

## Makes

- `films/<film>/product/product-bible.md` — template in [references/product-bible.md](references/product-bible.md)
- The product sheet spec in the bible; the plates themselves land in `films/<film>/plates/product/` and are registered in `plates/register.md`

## Workflow

1. **Collect the facts.** From the brand kit and product photos, fill every field of the product bible. Copy label text character for character, including line breaks, capitals and punctuation. List every gap and ask the user for it.
2. **List the states.** From the script and storyboard, list each state the product appears in (sealed, open, in hand, poured, empty). Each state gets its own short locked phrasing. Anything not listed is invariant.
3. **Write the locked product phrase.** One sentence, 15–35 words, naming the highest-drift features: form, colour, material and finish, and the one distinctive detail (cap, embossing, label shape). Write the Chinese rendering once, beside it ([../prompt-foundations/references/locked-text.md](../prompt-foundations/references/locked-text.md)).
4. **Specify the product sheet.** The views and rules in [references/product-sheet.md](references/product-sheet.md). Hand the spec to lira-image-prompts, which writes the Nano Banana Pro prompts and runs any fixes through its fix lane.
5. **Lock.** When the sheet passes [../director-eye/checks/plates.md](../director-eye/checks/plates.md) and the user approves it, mark each product plate `locked` in `plates/register.md`. From then on every image and shot showing the product attaches the product plate and pastes the locked phrase.

## Rules

- **Brand facts only.** Nothing about the product is invented, improved or "cleaned up". A real product with a slightly crooked label has a slightly crooked label.
- **Label text is sacred.** Quoted exactly, never translated, never paraphrased. If the model can't render it legibly, the fix is a closer shot or an edit pass, never different text.
- **Image plus text, always both.** Every product appearance attaches the locked product plate and pastes the locked product phrase.
- **One product, one bible.** Variants (sizes, flavours, colours) are separate entries with their own phrases and plates.
- **No competitor cues.** No other brand's shapes, colours or logos near the product; brand compliance is checked in [../director-eye/checks/brand-compliance.md](../director-eye/checks/brand-compliance.md).

## References

| File | What's in it | Read when |
|---|---|---|
| [references/product-bible.md](references/product-bible.md) | The product bible template and how to write the locked product phrase | Step 17 |
| [references/product-sheet.md](references/product-sheet.md) | The product reference sheet: views, label close-up, scale, Nano Banana Pro prompt spec, legibility limits | Step 20, and whenever a shot shows the product |
