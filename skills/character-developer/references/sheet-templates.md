# Sheet templates

The one set of character-sheet prompt templates for the whole pipeline. lira-image-prompts links here instead of keeping its own. Fill every `[slot]` from what the user told you; never invent. Each template produces **one standalone, copy-pasteable prompt**; never merge two.

All templates are written for Higgsfield Soul 2.0 house style, so lira-image-prompts only needs to tune them, not rewrite them:
- flowing prose panels, no capitalised section blocks;
- "film character sheet" / "studio photographs", never the phrase that triggers illustration (see [../../lira-image-prompts/references/anti-fail-rules.md](../../lira-image-prompts/references/anti-fail-rules.md));
- no keyword stacks ("8k", "HDR", "masterpiece");
- positive phrasing only ("plain unbranded garments", not "no logos");
- aspect ratio, resolution and Soul ID are set in the tool, never written in the prompt.

General prompt rules: [../../prompt-foundations/references/universal-rules.md](../../prompt-foundations/references/universal-rules.md). Tool facts: [../../tool-stack/references/image-models.md](../../tool-stack/references/image-models.md).

## Shared spec (every sheet)

These hold identity across the whole film. They're already folded into the templates.

| Element | Spec |
|---|---|
| Panel order | Chest-up portrait on the left (largest) · full-body front in the middle · full-body back on the right |
| Background | Deep neutral charcoal-grey seamless studio backdrop, identical in every panel (target value #3a3a3c, used by director-eye's colour check; don't put the hex in the prompt). Replace with the project's locked studio grey if the style prefix sets one. |
| Portrait panel | Head and upper chest, sharp focus on the eyes, soft catchlights in both eyes |
| Front panel | Relaxed neutral A-pose, arms slightly away from the body, weight even, head to feet in frame with even margins |
| Back panel | Same pose seen from behind: hair fall, back posture, garment fit, shoe heels |
| Light | Soft directional studio key from one side with gentle fill, natural shadow falloff, true-to-life skin with real texture and small imperfections, neutral white balance |
| Lens look | 85mm portrait look, controlled shallow depth of field |
| Grade | One line from the style prefix's colour field (e.g. "muted natural cool grade"); never invent one |
| Identity lock | "the same real person in all three panels, consistent across panels" + the identity descriptors restated word for word |
| Platform | Aspect 16:9, quality 2k, Soul ID once the face is locked — set in the tool |

**Image 1 convention.** After the master sheet exists, every later prompt opens with "Image 1 is the reference for [name]'s face and build" **and** restates the identity descriptors inline. The redundancy is deliberate insurance against drift.

---

## Template A — Master identity sheet (step 18)

```
Three studio photographs of the same [subject] arranged side by side on a deep neutral charcoal-grey seamless studio backdrop, a film character sheet: a chest-up portrait on the left, the largest panel, a full-body front photograph in the middle and a full-body back photograph on the right, the same real person in all three, consistent across panels.

The [subject]: [age] [ethnicity as a type] [man / woman / person], [height and build], [face shape and structure: cheekbones, jaw, nose], [distinguishing marks], [skin tone] with real texture and small natural imperfections, [eye colour] eyes with detailed irises, [brows], [hair: length, texture, colour, parting].

Wardrobe, identical in all panels: [base outfit — the locked phrase from the wardrobe bible if one exists, otherwise the user's description].

In the left panel, head and upper chest face the camera with sharp focus on the eyes, soft catchlights in both eyes and a [expression] expression. In the middle panel the [subject] stands facing the camera in a relaxed neutral A-pose, arms slightly away from the body, weight even, the whole figure from head to feet inside the frame with even margins. In the right panel the same pose is seen from behind, showing the hair fall, back posture, the fit of the clothes and the heels of the shoes.

Soft directional studio key light from one side with gentle fill and natural shadow falloff, true-to-life skin tones, neutral white balance, [colour grade from the style prefix], 85mm portrait lens look with controlled shallow depth of field, crisp photographic detail.
```

**Compact variant (~800 characters)** for tools that cap prompt length. Cut prose and repeated adjectives first; never cut the identity descriptors, the background or the per-panel framing.

```
Three studio photographs of the same [subject] side by side on a deep charcoal-grey seamless backdrop, a film character sheet, the same real person in all three. Left, largest: chest-up portrait, sharp eyes, soft catchlights, [expression]. Middle: full-body front, relaxed A-pose, arms slightly away, head to feet with even margins, wearing [base outfit]. Right: the same pose from behind, hair fall, garment fit, shoe heels. The [subject]: [age] [ethnicity] [man/woman], [build], [face and structure], [marks], [skin] with real texture, [eye colour] eyes, [hair]. Soft directional studio light with gentle fill, neutral white balance, [colour grade], 85mm look, controlled shallow depth of field.
```

**Fast path:** Cinema Studio AI Cast builds the master sheet from its own interface with no prompt. Offer it when speed matters more than full control.

## Template B — Costume-fitting multi-angle (single line)

Same anchor purpose as A, for generators that prefer one continuous instruction. Offer as an alternative, not a replacement.

```
Photographic film costume fitting with real skin detail, showing the same [age and subject description] from the front, three-quarter, side profile and back, dressed in [wardrobe summary] with [the signature piece], plain studio backdrop, even soft light, the same person in every angle.
```

## Template C — State sheet (step 19, one per state)

```
Image 1 is the reference for [name]'s face and build; keep the identity exactly: [identity descriptors, word for word].

Three studio photographs of the same [subject] side by side on a deep neutral charcoal-grey seamless studio backdrop, a film character sheet: chest-up portrait on the left, full-body front in a relaxed A-pose in the middle, full-body back on the right, the same real person in all three.

Wardrobe: [the locked outfit phrase, verbatim], [accessories present in this state].

State: [the change, described concretely and positively, e.g. "a fresh purple bruise on the left cheekbone, a split lower lip, dried blood at the right hairline, the left shirt sleeve torn open at the shoulder, the fabric soaked dark and clinging to the arm"].

Continuity — present: [what is there]. Changed: [what differs from the master sheet]. Missing: [what is gone, what they no longer hold].

Soft directional studio key with gentle fill, true-to-life skin with small imperfections, neutral white balance, [colour grade], 85mm portrait look with controlled shallow depth of field.
```

For an **ontological** state, the State line describes the absence directly and positively, e.g. "the mirror behind [name] shows the room exactly as it is, with empty space where [name] stands" or "hard noon sunlight passes straight through where the body is, the sand at the feet bright and evenly lit".

## Template D — Faceless anchor (step 19, always)

```
Image 1 is the reference for [name]'s build and wardrobe; keep the body, posture and proportions exactly: [build and height].

Four studio photographs of the same body side by side on a deep neutral charcoal-grey seamless studio backdrop: front, three-quarter, side and back, [build and height], wearing [locked outfit phrase, verbatim]. Each frame is cropped cleanly at the collarbone, so the photographs show the body from the shoulders down to the feet: shape, posture, proportions, stance and clothing.

Identical soft even studio lighting and grade in every frame, true-to-life fabric and skin tones, crisp photographic detail.
```

If the tool can't crop reliably, use the alternative: "the head turned fully away from the camera in every view, the back of the head and hair visible".

## Template E — Outfit sheet (step 19, one per wardrobe-bible outfit)

```
Outfit [ID] — [short name from the wardrobe bible].

Image 1 is the reference for [name]'s face and build; keep the identity exactly: [identity descriptors, word for word].

Studio photographs of the same [subject] in the same pose set as the master sheet, a full-body front view and a full-body back view on a deep neutral charcoal-grey seamless backdrop.

Wardrobe: [the outfit's locked phrase, verbatim], [expanded details from the bible's expanded block where the sheet needs them]. Plain unbranded garments and blank fabric surfaces.

Soft diffused studio key from [direction] with a subtle shadow on the floor, true-to-life skin and fabric tones, [colour grade].
```

## Template F — Bespoke accessory, object only (step 19)

Only for bespoke accessories, and only before the worn sheet. **After this prompt, stop and wait** for the user to bring the generated object back.

```
Photographic product still of [the accessory] alone, isolated on a plain neutral backdrop. [Material and finish], [era or style], [condition: new / worn / aged], [scale cue, e.g. "sized to sit in a palm"]. [Any engraving, inscription or symbol, described exactly]. Soft studio product lighting, sharp focus, fine true-to-life detail.
```

Generated with the prop route in [../../tool-stack/SKILL.md](../../tool-stack/SKILL.md).

## Template G — Character sheet with accessory (step 19)

### G-generic (no object image needed)

```
Image 1 is the reference for [name]'s face and build; keep the identity exactly: [identity descriptors, word for word].

Three studio photographs of the same [subject] side by side on a deep neutral charcoal-grey seamless studio backdrop, a film character sheet: chest-up portrait on the left, full-body front in a relaxed A-pose in the middle, full-body back on the right, the same real person in all three, wearing [locked outfit phrase, verbatim] and now [wearing / holding] [the accessory, e.g. "a plain black field watch on the left wrist and matte black sunglasses pushed up into the hair"].

Soft directional studio light with gentle fill, true-to-life skin with small imperfections, neutral white balance, [colour grade], 85mm portrait look with controlled shallow depth of field.
```

### G-bespoke (needs the returned object image as Image 2)

```
Image 1 is the reference for [name]'s face and build; keep the identity exactly: [identity descriptors, word for word].
Image 2 is the [accessory]; reproduce this exact object, same [material, engraving, shape].

Three studio photographs of the same [subject] side by side on a deep neutral charcoal-grey seamless studio backdrop, a film character sheet: chest-up portrait on the left, full-body front in a relaxed A-pose in the middle, full-body back on the right, the same real person in all three, wearing [locked outfit phrase, verbatim] and [wearing / holding] the [accessory] from Image 2 [where on the body / how it's held].

Soft directional studio light with gentle fill, true-to-life skin with small imperfections, neutral white balance, [colour grade], 85mm portrait look with controlled shallow depth of field.
```
