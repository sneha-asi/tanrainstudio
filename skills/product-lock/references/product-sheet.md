# Product reference sheet

The product's equivalent of a character's master identity sheet: the images every later product appearance must match. Generated in **Nano Banana Pro** (GPT Image 2 only if NBP can't hold exact typography; see [../../tool-stack/references/edit-models.md](../../tool-stack/references/edit-models.md)). lira-image-prompts writes and runs the prompts from this spec; fixes go through its [fix lane](../../lira-image-prompts/references/fix-lane.md).

## The views

One plate per view, each registered in `plates/register.md`.

| Plate | View | Why |
|---|---|---|
| `<name>_hero.png` | Three-quarter front, slightly above eye level | The default reference attached to shots |
| `<name>_front.png` | Straight front, label square to camera | Label legibility and proportions |
| `<name>_side.png` | Profile | Silhouette and depth |
| `<name>_back.png` | Back (only if the back is ever seen) | Back label, seams, cap from behind |
| `<name>_label.png` | Label close-up, filling the frame | Exact text and logo, used to check legibility |
| `<name>_scale.png` | In a hand or beside a common object | Scale, so shots don't make it giant or tiny |
| `<name>_<state>.png` | One per listed state (open, poured, empty…) | States must match the bible's state phrases |

**Platform parameters** (set in the UI, never in prompt text): 1:1 for single views (3:4 for tall products), highest available resolution.

## Prompt spec (what lira-image-prompts writes)

```
Image 1: <brand product photo, if supplied> — reproduce this product exactly as shown, same shape, colours, materials and label.

Photorealistic studio product photograph of <LOCKED PRODUCT PHRASE, pasted>,
<view from the table above>, on a seamless neutral backdrop matching the film's
look, <soft directional key light from the left, gentle fill>, the product sharp
from front edge to back edge.
The front label reads exactly "<label text, verbatim>" in <font description>,
<colour>, perfectly legible.
<Brand kit facts that apply, pasted>.
<Style prefix, EN image rendering — lighting and colour only>.
```

Rules for this sheet:
- **The brand's own product photo is the strongest reference.** Attach it as Image 1 whenever the brand supplied one.
- **Label text in quotes, exactly.** Font, weight and colour described in words.
- **Neutral backdrop, but the film's light.** The product sheet matches the style prefix's light and colour temperature so the product sits naturally in shots later.
- **No other branding in frame.** Clean surfaces stated positively ([../../prompt-foundations/references/universal-rules.md](../../prompt-foundations/references/universal-rules.md)).

## Legibility in shots

Video models rarely keep small text sharp. Plan shots around it:

| Shot size | What the label can carry |
|---|---|
| Insert / extreme close-up, product fills a third of the frame or more | Full label text, legible |
| Close-up | Logo and the largest line of text |
| Medium | Logo shape and label colour block only |
| Wide | Silhouette and colour only |

If the brief requires the label legible, storyboard (step 13) and shot planning (steps 21–23) must include at least one insert where the label fills enough of the frame. If a generated shot garbles the label, the repair is a closer framing or an edit pass on that shot's frames, never different text.

## Passing the sheet

The sheet is checked with the other plates ([../../director-eye/checks/plates.md](../../director-eye/checks/plates.md)): shape and colours match the brand photos, label text matches the bible character for character, every view shows the same product, no other brand marks. Then the user approves and the plates are marked `locked`.
