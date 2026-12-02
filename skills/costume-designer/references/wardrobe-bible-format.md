# Wardrobe bible and continuity formats

The exact templates for the four deliverables. Follow the field order: character-developer, seedance-2-pro-director, shotlist-builder and director-eye all read these shapes.

| § | Deliverable | Saved to | Step |
|---|---|---|---|
| 1 | Wardrobe bible | `wardrobe-bible.md` | 12, 15 |
| 2 | Continuity sheet | `continuity-sheet.md` | 12 |
| 3 | Prompt paste unit | inside each shot prompt | 19 |
| 4 | Costume pass | `shotlist/costume-pass.md` | 21 |

## 1. Character wardrobe bible

One file per film; one section per character.

```markdown
# Wardrobe Bible — <Film Title>
Production palette source: <moodboard handoff doc / user references / "none — flagged">

## <CHARACTER NAME> — <one-line identity>

**The argument** (2–4 sentences): what this wardrobe says about who they are,
and how it moves across the arc. Every outfit below must serve this.

**Color strip:** scene-by-scene hue/saturation/temperature travel, one line:
  Sc 1–4: <colors, state> → Sc 5–9: <shift> → Sc 10+: <endpoint>
**Environment check:** harmony/friction per key location, collisions flagged.
**Traceability:** which moodboard/reference decision each major choice comes from.

### Outfit <ID> — <name>
Status: <candidate | locked>   (the user picks from the outfit sheets; only `locked` outfits go into states and shots)
Sheet: <plates/characters/<name>/outfit-<ID>.png | "not yet generated">
Worn in scenes: <list, once locked>

**LOCKED PHRASE (EN, verbatim in every shot prompt):**
"<15–35 words: color + garment form + one distinctive detail + fabric surface>"

**锁定短语 (CN, verbatim in every 提示词 block):**
"<fixed Chinese rendering — translated once, here, never per-shot>"

**Kling variant (only if production uses Kling):**
"<15–20 word tightened version, repeated at prompt start and end>"

**EXPANDED BLOCK (for establishing/close shots):**
- Silhouette & fit: <shape against the body; what the fit says>
- Garments, layer by layer: <each garment: form, construction, closures>
- Fabric behavior: <per major garment: movement / light / wrinkle / aging —
  vocabulary from fabric-behavior.md>
- Color: <plain color words as they'd appear in a prompt; no hex>
- Wear map: <where the wear lives and what it says>
- Accessories: <each with its own consistency-critical detail>
- Period/culture verification: <what was verified, or [UNVERIFIED] tags>

**VARIABLE STATES (exhaustive — anything not listed is invariant):**
- <state name>: "<short locked phrasing for this state>"
- <state name>: "<...>"

**DAMAGE LEDGER (one-way; entries appear when story inflicts them):**
- Sc <N>: <damage> → carried in all later scenes until mended on screen.
```

Rules:
- Locked phrase names the 3–4 highest-drift-risk features. Distinctive beats generic.
- One canonical block per outfit. If a costume changes enough to need new locked
  wording (beyond a listed variable state), that is a NEW outfit with a new ID.
- Refer to the sheet by its path under `plates/`, never by an `@image` handle number (handles renumber per prompt).

## 2. Per-scene costume continuity sheet

```markdown
# Continuity Sheet — <Film Title>
| Scene | Character | Outfit ID | Variable states set to | Damage carried | On-screen change? |
|-------|-----------|-----------|------------------------|----------------|-------------------|
| 12    | Mira      | M-1       | pallu over head; sleeves n/a | —        | pallu slips to shoulder mid-scene (script beat) |
| 13    | Mira      | M-1       | pallu over left shoulder | cuff torn (Sc 12) | no |
```

- Every character in frame gets a row per scene, even if unchanged (unchanged is information).
- "On-screen change?" marks state changes that must happen inside a shot (these need
  their own prompt language) vs. between scenes (just different settings).
- Damage column inherits forward automatically; removal only via an on-screen mend.

## 3. Prompt-ready description block (the paste unit)

For **seedance-2-pro-director** (English single shots) — deliver:

```
Costume line for Character Anchor Block:
  <LOCKED PHRASE> + <current variable-state phrasings>
Reference line: "Use the outfit from Image 2 as the costume reference." (when a
  costume sheet exists — give its path under `plates/` so it can be mapped)
Continuity restatement (for the Continuity block): "<Character> keeps the same
  <garment nouns from the locked phrase> throughout."
```

For **shotlist-builder** (Chinese 提示词 blocks) — deliver the 锁定短语 plus the
variable-state phrasings in Chinese, plus a one-line 连续性 restatement of the
garment nouns, and give the sheet path for handle mapping.

## 4. Costume pass (shotlist review)

Procedure:
1. Extract every garment mention per character per shot/prompt.
2. Diff against the bible. No bible? Diff against first appearance, then offer to build one.
3. Flag, one line each:

```
⚠️/⚠️⚠️⚠️ | <shot/prompt ID> | <character> | <problem class> | <exact corrected wording>
```

Problem classes: `locked-phrase drift` (paraphrased/reworded), `missing fabric behavior`,
`unauthorized state change` (variable state changed with no continuity-sheet row),
`self-healed damage`, `palette collision` (against location palette), `period/culture error`
(cite indian-textiles.md item or the verified source), `generic garment` ("blue shirt"-grade
description that will drift).

Severity: ⚠️⚠️⚠️ for anything that breaks identity persistence across shots (drifted locked
phrase, healed damage, changed garment form); ⚠️ for texture/behavior omissions that
degrade realism but not continuity.

Always give the corrected wording — a flag without the fix is half a review.
