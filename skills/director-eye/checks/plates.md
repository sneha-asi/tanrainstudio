# Check — Plates (character, location, prop)

**After steps 18–20.** Checked against the moodboard and against each other. Looks for face drift, lost likeness and fake-looking AI textures.

Inputs: every plate, `plates/register.md`, the master identity sheet per character, `style-prefix.md`, colour board swatches, `wardrobe-bible.md`, character briefs (marks, states). Record format: [verdict-format.md](verdict-format.md).

Thresholds marked *(tune)* are starting values — calibrate on the first locked master sheet plus one deliberately wrong face.

## Identity (character plates)

| ID | Check | Method | Sev |
|---|---|---|---|
| S1 | Same face on every plate of one character: face-embedding cosine similarity to the master identity sheet ≥ 0.5 *(tune)* — [../tools/face_check.py](../tools/face_check.py). Make other views as edits of the master, not new generations: a new generation from the same text scored 0.05. | CODE | BLOCK |
| S2 | Different characters look different: similarity between any two characters' master sheets < 0.35 *(tune)*. | CODE | BLOCK |
| S3 | Every panel shows one face (no extra or merged faces). | CODE | BLOCK |
| S4 | Distinguishing marks from the brief (scar, mole, earring, hair) are present on every plate, on the same side. | VISION | BLOCK |
| S5 | The faceless anchor shows no legible facial features in any view. | CODE + VISION | BLOCK |
| S6 | State plates carry earlier damage forward (a cut in state 2 is still there in state 3). | VISION | BLOCK |

## Look (all plates)

| ID | Check | Method | Sev |
|---|---|---|---|
| S7 | Dominant colours sit inside the colour board's palette (palette distance under threshold *(tune)*). Plates on studio grey are checked on wardrobe and skin only. | CODE | WARN |
| S8 | Temperature matches the board: no warm leak in a cold film, and the reverse. | VISION | BLOCK |
| S9 | Reads as a photograph, not illustration, 3D render or game CG. | VISION | BLOCK |
| S10 | No AI texture slop: plastic or waxy skin, smeared hands, melted fabric, garbled text. | VISION | BLOCK |
| S11 | Era, texture and mood match the style prefix's Style, Skin and Physics lines. | VISION | WARN |
| S12 | Wardrobe matches its locked phrase: garment form, colour and the one distinctive detail are visible. | VISION | BLOCK |
| S13 | Sheet layout matches the template: panel order and backdrop (target #3a3a3c) — [../../character-developer/references/sheet-templates.md](../../character-developer/references/sheet-templates.md). | VISION | WARN |

## Safety

| ID | Check | Method | Sev |
|---|---|---|---|
| S14 | Likeness: the face reads as an original face in a casting type, not a clone of an identifiable real person. A read on resemblance, not a legal ruling; flags go to the user. Procedure: [../../character-developer/references/sheets.md](../../character-developer/references/sheets.md). | VISION + HUMAN | BLOCK |
| S15 | No brand logos or readable trademarks other than the brand's own, and the brand's own only on the product plates or where the brief places them. | VISION | BLOCK |

### Product sheet (product-lock)

| ID | Check | Method | Sev |
|---|---|---|---|
| S16 | Every view shows the same product: shape, proportions, colours and materials match the product bible and the brand's product photos. | VISION | BLOCK |
| S17 | Label text matches the product bible character for character on the front and label plates (OCR, then string match). | CODE | BLOCK |
| S18 | Logo placement and size relative to the label match the bible. | VISION | BLOCK |
| S19 | Every listed state has its own plate, and each matches its state phrase. | CODE + VISION | BLOCK |
| S20 | The scale plate gives a believable size against the hand or reference object. | VISION | WARN |
| S21 | No stray text on any plate: OCR finds no readable text except the product label on product plates — [../tools/text_check.py](../tools/text_check.py). Never put measurements or numbers in image prompts; models print them. | CODE | BLOCK |
| S22 | Location and prop plates show only what's always there: no element from `setups.csv` that belongs to a later beat (e.g. lights in an empty location) — [story-order.md](story-order.md). | VISION | BLOCK |

**On fail:** product facts (S16–S19 when the bible is wrong or incomplete) go to product-lock first. A local fault (one mark missing, one texture patch, one wrong letter) goes through the fix lane — [../../lira-image-prompts/references/fix-lane.md](../../lira-image-prompts/references/fix-lane.md). A global fault (wrong face, wrong look; S1, S2, S9) is regenerated, not edited. Cap: 3 attempts per plate, then Tan.

**Gate:** every plate `locked` in `plates/register.md`. **No video before this.**
