# Location and prop templates

Character sheet templates are owned by character-developer: [sheet-templates.md](../../character-developer/references/sheet-templates.md). Lira tunes those for the model; she doesn't keep a second copy.

Platform parameters are set in the UI, never in the prompt. Model facts: [tool-stack/references/image-models.md](../../tool-stack/references/image-models.md).

---

## Location plate — Soul Cinema (step 20)

**Platform parameters:** Soul Cinema · 16:9 by default (21:9 cinemascope only if the film's style prefix sets it) · 2k.

```
[Camera anchor — the hardest part; anchor it hard]. [Location identity].
[Key architectural or natural elements]. [Light source + direction + temperature].
[Secondary elements receding into depth], composed on the rule of thirds.
[Palette line from the style prefix, in the 60/30/10 wrapper]. [Style prefix, EN image rendering].
[Emptiness stated positively if the location must be empty: "empty deserted interior, bare walls, still air"].
```

### Camera-anchor tips (the recurring pain point)

- **Simple beats abstract.** "High angle three-quarter wide shot, camera high above the room looking diagonally down at a 45-degree angle" works. CCTV, fisheye or extreme-corner jargon often fails or over-distorts.
- **Use real equipment and genre terms** ("24mm wide", "real estate interior photograph") rather than abstract geometry.
- **Stubborn geometry** (floor-plank direction and the like): anchor it in the positive description and reframe ("horizontal stripe pattern, no vanishing point in the floor" rather than fighting "planks").
- **Frame within a frame** (interior to exterior through a doorway or window): put the foreground walls as dark silhouettes around the opening.
- **No optics or DOF words** on locations; they belong to characters.
- **One technical line only.** Soul Cinema carries film grain and texture natively; don't stack grain words.

### Several views of one location

Generate the main view first and lock it. Other angles are a **view change** (GPT Image 2 by default, or NBP with the new object layout spelled out): see [fix-lane.md](fix-lane.md#view-changes).

---

## Prop plate (step 20)

**The brand's product is not a prop.** It has its own bible and sheet spec in [product-lock](../../product-lock/references/product-sheet.md); write those prompts from that spec, not from this template. This template is for every other object in the story.

**Routing.** Harness (API): prop plates are generated in **Soul Cinema** and edited or varied with **Kling Image 4.0 edit**, which holds exact printed text (tested). Manual work in the Higgsfield web app: **Nano Banana Pro**, or **GPT Image 2** for exact typography. Describe a prop by shape, size and material, never by name alone, and never put measurements or numbers in the prompt: models print them.

**Platform parameters:** 1:1 (3:4 for tall props) · up to 4k in NBP / GPT Image 2.

```
Photorealistic [top-down / three-quarter overhead] product photograph of [prop]
on a [neutral grey concrete] surface, [soft directional light from the left],
isolated subject. [Concrete description: materials, finish, scale cue, wear state].
[Exact printed text in quotes with font, weight, colour — only if the prop carries text].
[Clean surfaces stated positively: "plain unbranded wrapper, blank matte surface"].
[Style prefix, EN image rendering].
```

### Prop rules

- **Each state is a separate asset:** clean, damaged and bloodied are three plates, each registered.
- **Bespoke story objects** (an engraved locket, the film's symbol made physical) are generated in isolation first, then worn on the character sheet: the order is owned by [character-developer](../../character-developer/references/sheets.md).
- **Trigger-word caution:** device and weapon props can hit safety filters. Describe them by neutral materials and function ("retro industrial electronic assembly with a numerical readout") rather than weapon or explosive terms.
- **No logos:** remove brand names everywhere and state the clean surface positively.
