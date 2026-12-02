# Image anti-fail rules

These prevent the most common image failures: mushy output and drift away from the photographic look. They add to the [universal rules](../../prompt-foundations/references/universal-rules.md) (concrete language, positive phrasing, platform parameters out of the prose, no real names or brands, in-frame text, reference roles, density), which are not repeated here.

## 1. Prose, not keyword stacks

Image models parse coherent, flowing scene descriptions. Write sentences.

- Generation prompts: natural prose. No capitalised section headers, no LEFT / MIDDLE / RIGHT blocks; describe panels in prose.
- Edit prompts are the exception: the CHANGE / PRESERVE EXACTLY blocks in [fix-lane.md](fix-lane.md) are structured on purpose.

## 2. Technical light and real materials

- Light: name the source, direction, ratio and falloff. "Single overhead key light, soft 2:1 ratio, smooth falloff" beats "dramatic cinematic lighting".
- Materials: material plus finish. "Board-formed concrete", "oxidised copper verdigris", "matte tussar silk".
- Camera language works on images: focal length, angle, shot size, depth of field.
- **Optics and depth-of-field words belong on characters, not locations.** On a location plate, describe the camera position and let the plate stay deep-focused; DOF words make location plates mushy.

## 3. Palette

- Percentages read well on every model: "palette of 60% warm ochre, 30% deep charcoal, 10% rust-red". Name real hues in words and keep the 60/30/10 logic.
- **Derive the split from the style prefix and colour board** (or the user's instructions and uploaded references). Never invent a palette over them.
- The wrapper sentence that carries the palette is in [building-blocks.md](building-blocks.md).

## 4. Character consistency comes from the identity lock

Identity is carried by Soul ID (platform parameter on Soul 2.0 and Soul Cinema) and the locked plate as a reference. Prose anchors ("the same real person in all three panels", "consistent across panels") reinforce it. Never rely on prose alone for a face across generations.

## 5. Illustration drift (photoreal work)

Certain words pull photoreal models toward concept art.

| Avoid on photoreal | Use instead |
|---|---|
| "character reference sheet" | "film character sheet", "studio photographs" |
| "painterly" | (drop it; keep "painterly" only for deliberately painterly environment plates) |
| "concept art", "illustration", "render" | "cinematic film still", "photograph" |

Fix drift by **strengthening the photographic anchors** (film-stock register, lens, real materials, "cinematic film still"), never by adding "not illustration, not cartoon".

## 6. Tattoos and marks

Vague "tattoos" smear. Name a concrete, real design ("classic swallow on the left wrist", "old-school dagger on the right forearm") and add "clean line-work". Same for scars and birthmarks: shape, size, side, exact position.

## 7. Multi-character frames

Several people in one generated still tend to merge faces or swap features. Keep plates to one character. For scene stills with two or more people, give each person a separate position and descriptor block and a separate reference image, and expect to fix in NBP.

## 8. Rule of thirds

Add "rule of thirds" (or a specific thirds placement) to every image prompt except character sheets, which are centred studio panels.

## Pre-send checklist

- [ ] Model chosen by the [tool-stack routing table](../../tool-stack/SKILL.md); character sheets may use the AI Cast fast path.
- [ ] Aspect ratio, quality, Soul ID and reference set in the UI, absent from the prompt text.
- [ ] Natural prose; CHANGE / PRESERVE blocks only in edits.
- [ ] Positive phrasing; in edits, every removal paired with what fills the gap.
- [ ] Technical lighting (source, direction, ratio, falloff); concrete materials with finish.
- [ ] Palette taken from the style prefix and colour board, not invented.
- [ ] Locked text (identity descriptors, wardrobe phrase, style prefix image rendering) pasted exactly, in assembly order.
- [ ] Characters: Soul ID set plus prose anchors.
- [ ] Rule of thirds everywhere except character sheets.
- [ ] No brands, IP or real people's names.
- [ ] Not bloated: about 80–150 words, under ~1,500–2,000 characters, filler cut.
