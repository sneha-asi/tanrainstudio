# Part 2 — The sheets (steps 18–19)

Now you write prompts. Templates are in [sheet-templates.md](sheet-templates.md); fill every slot from what the user told you, never from your own invention. If a slot needs a creative choice you don't have, ask before writing the prompt.

Which tool generates each sheet, and its limits (aspect ratios, reference images, Soul ID), live in [../../tool-stack/references/image-models.md](../../tool-stack/references/image-models.md). lira-image-prompts tunes each prompt for that tool before the user generates it.

## Dependency order (fixed, don't reorder)

```
B1 identity sheet ─► B2 outfit sheets ─► B3 accessories ─► B4 state sheets ─► B5 faceless anchor
```

State sheets render the **chosen wardrobe** with the **worn accessories** on the body. If either is locked after the states, every state has to be regenerated or patched. So outfits and accessories lock first, and the faceless anchor comes last, once body and wardrobe are settled. If the character's wardrobe changes per scene rather than staying one uniform, lock each per-scene outfit in B2 and carry it into its matching state in B4.

Every sheet gets a row in `plates/register.md` with status `candidate`. Only the user moves a sheet to `locked`, after it passes [../../director-eye/checks/plates.md](../../director-eye/checks/plates.md).

---

## B1 — Lock the physical identity (the anchor)

**Ask first** (in Socratic mode ask; in Assisted mode offer options; either way the person decides, because the look is theirs): age, ethnicity and skin tone, face shape and structure, hair, eyes, brows, distinguishing marks (freckles, scars, earring), build and height, and the body-truth from the brief's "cost on the body".

**Then write** the master sheet prompt (Template A). Offer two alternatives:
- **Fast path:** Cinema Studio AI Cast builds a consistent reference sheet from its own interface, with no prompt. Offer it whenever speed matters more than full control.
- **Single-line variant** (Template B) for generators that prefer one continuous instruction.

Wait for the user to generate it and bring it back before building any dependent sheet.

**Write the identity descriptors once.** The age, face, hair, eyes, marks and build wording in the master prompt becomes the character's locked identity descriptors. Every later prompt restates them **word for word** (see [../../prompt-foundations/references/locked-text.md](../../prompt-foundations/references/locked-text.md)).

### Converging toward a reference face

When the user is steering toward a particular look (often a real actor or model), text describes a *type*, never a *person*: repeated text-only runs roll a new face every time. To close the gap:
1. Attach the user's clearest front-on reference as an **image reference** in the generator.
2. The moment a run lands, **lock it** (save it as a reusable reference, e.g. a Soul ID) so every later sheet inherits that exact face instead of re-rolling.
3. Converge **feature by feature** ("eyes rounder", "jaw softer", "curls shorter"). Ask which single feature is most off rather than re-describing the whole face. Never over-correct into generic model-sharp features.

### Likeness-safety gate (run it every time a face lands, without being asked)

When the user is building toward a real person's look, after each generated face give an honest **visual-similarity read**:
- Does it look like a **clone of a specific identifiable person**, or an **original face in the same casting type**? Type, not token, is the legitimate target and low-risk. Convergence onto one real person's exact features is the line. Say plainly which you see.
- Be honest about the limit of that read: you assess **resemblance and risk**, you do **not** give legal rulings. Right-of-publicity and likeness law vary by territory and are unsettled for AI faces, so never certify anything as "legally fine".
- Flag low-risk keepers as low-risk; flag convergence so the user can nudge it back off the person.
- Remind the user: never name or imply the real person anywhere (prompts, filenames, captions, "inspired by"). For commercial or wide release, a one-time check with an entertainment or IP lawyer in their jurisdiction is the real safeguard.

director-eye repeats this as a gate check (S13); you run it first, at the source.

---

## B2 — Outfit sheets

You **render**, you don't design. costume-designer designs the wardrobe at step 15 and writes each outfit into `wardrobe-bible.md` with a locked phrase and status `candidate` or `locked`. For the lead, the bible should hold **10 or more candidate outfits**, variations inside one coherent wardrobe identity.

For each bible outfit, write one outfit sheet prompt (Template E):
- Paste the outfit's **locked phrase verbatim** into the wardrobe line. Never paraphrase it.
- Open with the Image 1 identity reference and the identity descriptors.
- If outfits start drifting off the moodboard aesthetic or off-palette, flag it to costume-designer rather than fixing it in the prompt.

The user picks the look (or the per-scene set) from the generated sheets. costume-designer marks the chosen outfits `locked` in the bible. Only locked outfits go into B4.

If no wardrobe bible exists yet, stop and send the user to costume-designer.

---

## B3 — Accessories

Ask whether the character has any. For **each**, ask first: **generic or bespoke?**

| Type | Example | Flow |
|---|---|---|
| Generic | plain watch, ordinary sunglasses, standard backpack | Straight to a character sheet with the accessory described inline (Template G-generic). |
| Bespoke | engraved locket, one-of-a-kind weapon, the film's symbol made physical | 1. Object-only prompt (Template F). 2. **Stop and wait** for the user to bring back the generated object. 3. Character sheet that references both the face and the object image (Template G-bespoke), so the object is reproduced, not re-imagined. |

Never write the bespoke worn sheet before the object image exists. That ordering is the point.

Resolve every accessory here, before B4. For each, note **which states it's present or absent in** (an object can be worn early and lost later), because B4 must render that continuity from the first generation.

---

## B4 — State sheets

Injuries, clothing changes, props held, things missing. **Lock every state the story needs before generating anything**: this is script-supervision discipline, and it's what stops continuity drifting across shots.

- Get the user to list the states from the **script** and the brief's **cost on the body**, not from imagination.
- States can be physical (bruised, soaked, exhausted) or ontological (loses their reflection, their shadow, turns transparent). Ontological states are often shot or VFX problems rather than character sheets, so ask whether each one earns a sheet.
- Each state renders the **locked B2 outfit** carrying the **locked B3 accessories** (present or absent per your notes).
- One prompt per state (Template C), anchored to the B1 face, each with a continuity line: **present / changed / missing**.
- **Marks carry forward.** A cut that appears in one state stays in every later one; it doesn't heal between sheets. Damage to clothing is tracked in costume-designer's damage ledger; keep the two in step.

---

## B5 — Faceless wide-shot anchor

Always produce one (Template D). The face is cut (crop above the collarbone, or head turned fully away) so no facial features are legible.

Why: when a video generator is handed a wide shot that includes a face, it grabs that low-resolution face and the identity drifts. The faceless anchor fixes body, posture, proportions and wardrobe, and forces the model to take the face from the dedicated close-up instead.

---

## Plate list (keep it current)

| Sheet | Template | Status | File |
|---|---|---|---|
| Master identity | A | candidate / locked | `plates/characters/<name>/master.png` |
| Outfit <ID> | E | … | `plates/characters/<name>/outfit-<ID>.png` |
| Accessory <name> (bespoke object) | F | awaited / back | `plates/props/<accessory>.png` |
| Worn accessory | G | … | `plates/characters/<name>/accessory-<name>.png` |
| State <name> | C | … | `plates/characters/<name>/state-<name>.png` |
| Faceless anchor | D | … | `plates/characters/<name>/faceless.png` |
