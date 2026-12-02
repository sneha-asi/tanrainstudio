# Check — Characters, wardrobe, acting and product

**After steps 14, 15, 16 and 17.** Checked against the locked script, the approved look (`style-prefix.md`) and the brand kit. These documents produce the locked text pasted into every prompt, so a fault here spreads to every shot.

Inputs: `characters/<name>/brief.md` ([format](../../character-developer/references/arc.md)), `wardrobe-bible.md` and `continuity-sheet.md` ([format](../../costume-designer/references/wardrobe-bible-format.md)), `characters/<name>/acting-profile.md` ([format](../../acting-director/references/master-profile-and-voice.md)), `product/product-bible.md` ([format](../../product-lock/references/product-bible.md)), `script.md`, `style-prefix.md`, `brand/`. Record format: [verdict-format.md](verdict-format.md).

## Step 14 — Character brief

| ID | Check | Method | Sev |
|---|---|---|---|
| CH1 | Every character with lines or more than one shot has a `brief.md` with journey, why, want, need, daily texture and cost on the body. | CODE | BLOCK |
| CH2 | Want and need are different things, and granting the want leaves the need unmet. | TEXT | WARN |
| CH3 | The brief agrees with the script: nothing in it contradicts what the character does on screen. | TEXT | BLOCK |
| CH4 | The cost on the body is concrete enough to show on a state sheet (marks, wear, posture), or the brief says the story has none. | TEXT | WARN |

## Step 15 — Wardrobe bible

| ID | Check | Method | Sev |
|---|---|---|---|
| WB1 | Every outfit worn in the script has one canonical block with a locked phrase in English and a fixed Chinese rendering. | CODE | BLOCK |
| WB2 | Each locked phrase names colour, garment form, one distinctive detail and fabric surface, in 15–35 words. | TEXT | BLOCK |
| WB3 | Every major garment specifies movement, light, wrinkle and wear ([fabric behaviour](../../costume-designer/references/fabric-behavior.md)). | TEXT | WARN |
| WB4 | Variable states are listed; anything not listed is treated as fixed. | CODE | WARN |
| WB5 | Period and cultural details are verified or tagged `[UNVERIFIED]`. | CODE | WARN |
| WB6 | The continuity sheet has a row for every character in every scene, with damage carried forward. | CODE | BLOCK |
| WB7 | Wardrobe colours sit with the style prefix and the brand kit (harmony or deliberate contrast, not by accident). | TEXT | WARN |

## Step 16 — Acting profile and voice

| ID | Check | Method | Sev |
|---|---|---|---|
| AP1 | Each speaking or featured character has a master profile and a voice prompt. | CODE | BLOCK |
| AP2 | The profile describes only observable behaviour; every tic has a trigger; there is at least one "However, when…" crack. | TEXT | WARN |
| AP3 | Eye life is written explicitly (gaze targets, blink quality, catchlights). | TEXT | BLOCK |
| AP4 | No wardrobe, camera or colour in the profile. | TEXT | WARN |
| AP5 | The voice prompt has an English and a fixed Chinese version, and agrees with the vocal profile. | CODE | BLOCK |

## Step 17 — Product bible

| ID | Check | Method | Sev |
|---|---|---|---|
| PB1 | Every product that appears in the script has a product bible entry. | CODE | BLOCK |
| PB2 | Label text is copied character for character from the brand kit; nothing is paraphrased or corrected. | CODE | BLOCK |
| PB3 | Shape, materials, finish and colours are stated in words; logo placement is described. All trace to the brand kit. | TEXT | BLOCK |
| PB4 | The locked product phrase exists in English and Chinese. | CODE | BLOCK |
| PB5 | Every product state used in the script (open, closed, in use) is listed. | TEXT | WARN |

**On fail:** CH → character-developer; WB → costume-designer; AP → acting-director; PB → product-lock (and brief-intake if the brand kit is missing a fact).

**Gate:** all four documents pass → reference images (steps 18–20) can be generated.
