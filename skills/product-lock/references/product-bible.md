# Product bible

One file per film, one section per product. Saved as `films/<film>/product/product-bible.md`. Every fact is transcribed from the brand kit or the brand's product photos; a field with no source is marked `MISSING — ask the brand`, never guessed.

## Template

```markdown
# Product bible — <Film Title>
Source: <brand kit files and product photos used, with paths under brand/>

## <PRODUCT NAME> — <variant: size / flavour / colour>

**Role in the story:** <one line from the brief: hero object, gift, the thing that changes the scene…>

**Form factor:** <shape in plain words: tall cylindrical glass bottle, squat tin, folded pouch>
**Scale:** <real dimensions if given, plus a scale cue: "fits in one palm", "knee-high">
**Materials and finish:** <per part: frosted glass body, brushed aluminium cap, matte paper label>
**Colours (in words, no hex):** <per part: deep forest-green glass, cream label, gold foil text>
**Distinctive detail:** <the one thing that makes it recognisable: embossed crest on the shoulder, wax seal, notched cap>

**Label text (verbatim, front):**
"<exact text, line by line, including capitals and punctuation>"
Font description: <e.g. tall condensed serif, all caps, gold foil>

**Label text (verbatim, back / side):** "<…>" or "not shown in this film"

**Logo:** <what it looks like, where it sits on the product, its size relative to the label>

**States the story needs** (anything not listed is invariant):
- <state>: "<short locked phrasing, EN>" / "<ZH>"
- <state>: "<…>"

**LOCKED PRODUCT PHRASE (EN, verbatim in every prompt showing the product):**
"<15–35 words>"

**锁定短语 (ZH, verbatim in every 提示词 block showing the product):**
"<fixed Chinese rendering — written once, here>"

**Plates:** plates/product/<name>_<view>.png (status in plates/register.md)

**How it may be shown (from the brief):** <legal or brand rules: always label-forward, never opened on screen, no consumption shown, required on-pack claims…>
```

## Writing the locked product phrase

Name the three or four features most likely to drift, in this order: **form → colour → material and finish → the distinctive detail.** Concrete nouns, no adjectives that mean nothing to a camera.

| Weak (drifts) | Locked (holds) |
|---|---|
| "a premium candle in a nice jar" | "short wide amber-glass candle jar with a brushed brass lid, cream paper label with a thin gold border, embossed sun emblem on the glass shoulder" |
| "the brand's water bottle" | "tall matte-black steel water bottle with a bamboo screw cap, white wordmark running vertically up the front" |

Label text is **not** part of the phrase; it travels separately, in quotes, wherever the label is visible ([../../prompt-foundations/references/locked-text.md](../../prompt-foundations/references/locked-text.md)).

## Changing the bible

Only the brand's facts change it. If the product changes (new label, new cap), it's a new variant entry with its own phrase and plates, and every prompt that used the old one is marked stale.
