# Check — Brand compliance

Runs twice:
- **Step 26, before generation.** On the plan: brief, script, `hook.md`, storyboard, shot prompts, plates, music licences, `safety.md`, `cost-estimate.md`. Ends with **APPROVAL D**, the go/no-go for spending credits.
- **Step 30, on the finished film.** On every export in `final/`, run on frames at 0/25/50/75/100% of each shot plus every caption and end-card frame. Frame extraction: [../../video-making/references/ffmpeg-recipes.md](../../video-making/references/ffmpeg-recipes.md).

Inputs: `brief.md` (claims, legal notes, required disclaimers, AI-disclosure rule), `brand/` (the kit as the brand supplied it), `product/product-bible.md`, `safety.md` (the user's disclaimers and things to avoid, collected by [brief-intake](../../brief-intake/SKILL.md)), `audio/temp/log.md` and the final music licences, `cost-estimate.md`. Record format: [verdict-format.md](verdict-format.md).

These are checks against what the brand and the user stated. They are not legal advice; anything flagged as a legal risk goes to the user to clear with the brand.

## Brand kit and product

| ID | Check | Step 26 | Step 30 | Method | Sev |
|---|---|---|---|---|---|
| BC1 | Brand colours, typography mood and tone in the plan and the film follow the brand kit; nothing contradicts it. | ✓ | ✓ | TEXT + VISION | BLOCK |
| BC2 | The logo is the brand's own file, used as the kit's rules allow (clear space, colour versions, minimum size); never redrawn by a model. | ✓ | ✓ | CODE + VISION | BLOCK |
| BC3 | The product matches the product bible in every appearance; the label is legible wherever the brief requires it (OCR, then string match). | ✓ (plates, prompts) | ✓ | CODE + VISION | BLOCK |
| BC4 | The product is shown only in ways the brief allows (e.g. never opened, no consumption on screen). | ✓ | ✓ | TEXT + VISION | BLOCK |

## Claims, disclaimers and things to avoid

| ID | Check | Step 26 | Step 30 | Method | Sev |
|---|---|---|---|---|---|
| BC5 | Every claim in the script, captions and end card (benefits, prices, "best", "natural", health or environmental claims) appears in the brief as approved by the brand. Unlisted claims are flagged. | ✓ | ✓ | TEXT | BLOCK |
| BC6 | Every disclaimer the brief or the user requires is planned (step 26) and on screen, readable and on screen long enough to read (step 30: at least 1 s per 3 words *(tune)*). | ✓ | ✓ | TEXT / CODE + VISION | BLOCK |
| BC7 | None of the user's "things to avoid" appear: in the script, prompts and storyboard (step 26), or in any frame or caption (step 30). | ✓ | ✓ | TEXT / VISION | BLOCK |
| BC8 | AI disclosure is present where the brief or the target platform requires it. | ✓ | ✓ | TEXT / VISION | BLOCK |

## Other brands, people and rights

| ID | Check | Step 26 | Step 30 | Method | Sev |
|---|---|---|---|---|---|
| BC9 | No competitor or third-party logos, products, packaging or trademarks in frame. | ✓ (plates, storyboard) | ✓ | VISION | BLOCK |
| BC10 | No character reads as a clone of an identifiable real person (the likeness read in [plates.md](plates.md) S14, repeated on final frames). | ✓ | ✓ | VISION + HUMAN | BLOCK |
| BC11 | Every music track, SFX and voice in the final mix has a licence that covers commercial use on the brief's platforms; temp tracks are gone unless cleared. | — | ✓ | CODE | BLOCK |
| BC12 | No research reference (scraped image, clip or hook text) appears in any output or was used as a generation reference unless the brand owns it ([../../trend-research/SKILL.md](../../trend-research/SKILL.md)). | ✓ | ✓ | CODE + TEXT | BLOCK |
| BC13 | Nothing in the film breaks the target platform's ad or content rules listed in the brief. | ✓ | ✓ | TEXT + VISION | WARN |

## Approval

| ID | Check | Step 26 | Step 30 | Method | Sev |
|---|---|---|---|---|---|
| BC14 | **APPROVAL D:** the user confirms the disclaimers, the things to avoid and the credit estimate (credits used + 10%, see [../../../docs/pricing.md](../../../docs/pricing.md)). Generation starts only after this. | ✓ | — | HUMAN | BLOCK |

**On fail:** BC1, BC2 → the brand kit as supplied (brief-intake); never regenerate the logo. BC3, BC4 → product-lock (facts) and the repair loop or fix lane (images). BC5–BC8 → brief-intake (claims, disclaimers, things to avoid) and hook-writer (captions, end card). BC9, BC10 → the shot's repair loop or the plate's fix lane. BC11 → sound-designer. BC12 → trend-research and the skill that used the reference. BC13 → the user. BC14 → the user changes the plan or the estimate is redone.
