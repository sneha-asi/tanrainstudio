# Fix lane and variations

Used when a plate fails [director-eye/checks/plates.md](../../director-eye/checks/plates.md), and whenever a variation of a locked plate is needed. Model facts: [tool-stack/references/edit-models.md](../../tool-stack/references/edit-models.md).

## First decide: fix or regenerate?

| The problem is… | Do this |
|---|---|
| Local: one missing mark, a bad hand, a stray object, one patch of plastic skin | **Fix** in the lane below |
| Global: wrong face, wrong look or grade, wrong composition, illustration drift | **Regenerate** in the original Soul model with a corrected prompt. An edit can't rebuild a frame |

## The lane (fixed order)

**In the harness (API):** Nano Banana Pro is disabled on the Higgsfield API, and Seedream 4.5 and GPT Image 2 aren't on it, so the harness uses **Kling Image 4.0 edit** (keeps the original, exact text; tested) for edits, props and the product, and **Qwen Image 3 edit** for fast variations. A rebuild is a regeneration. The lane below is Tan's manual lane in the Higgsfield web app. The harness lane: **Kling Image 4.0 edit → regenerate**, chosen by [shot-doctor](../../shot-doctor/SKILL.md).

```
1. Nano Banana Pro   — every edit starts here
2. Seedream 4.5      — only if the remaining problem is texture slop (skin, fabric, surfaces)
3. GPT Image 2       — last resort: the smallest local fix NBP couldn't take
```

**Attempt cap:** 3 attempts per plate across the lane, then flag for the user.

**One change per pass.** Never bundle two fixes into one edit.

**If the user says you overdid it**, you changed too much: lock more, change less.

---

## Surgical edit template (NBP, and the base for GPT Image 2)

```
Edit the image: [one-line goal].

CHANGE: [only the single thing that changes, described precisely].

PRESERVE EXACTLY:
- [every element that must stay identical: face, identity descriptors, clothing (paste the wardrobe locked phrase), props, positions, wall and floor, camera angle, all existing shadows]
- Colour grade, palette, contrast, grain, falloff

ONLY CHANGE: [restate the one change]. 100% identical otherwise.
```

- In edit prompts, **removal is allowed** ("Remove the lamppost"), but always say what fills the gap ("continuous brick wall behind it").
- The edit is post-processing of the **original**. The original stays the base; nothing outside CHANGE moves.

## Seedream 4.5 texture pass

Its only role is reviving sloppy AI textures. Never give it a point edit.

```
Revive the sloppy AI textures in this image.

CHANGE: restore natural texture on [skin pores and fine facial detail / fabric weave and fibre / ground dirt and surface wear — name only the surfaces that need it].

PRESERVE EXACTLY: composition, identity and face structure, clothing, lighting direction, colour grade, palette, grain.
```

## GPT Image 2 (last resort)

Same surgical template with the **narrowest possible CHANGE** and the **most exhaustive PRESERVE list**: the model touches the whole frame, so everything not listed is at risk.

## View changes

A new angle of a locked location (reverse angle, new camera position).

- **Default: GPT Image 2.** It handles new viewpoints well.
- **On NBP**, force the model to understand the new arrangement. Spell out the mirrored layout object by object: "In the main view the sofa is on the right; in this reverse view the sofa is on the LEFT, and the doorway behind the camera is now visible ahead." Anchor every major object's new position. Without it NBP scrambles the geometry.
- Lock the new view as its own plate in `plates/register.md`, linked to the main view.

## Variations (NBP, steps 19–20)

Variations of a locked character, location or prop (another pose, time of day, a costume state) use the surgical template with the locked plate as Image 1: CHANGE is the variation, PRESERVE EXACTLY holds identity, wardrobe, layout and grade. Each variation is a new plate entry, not a replacement of the locked one.
