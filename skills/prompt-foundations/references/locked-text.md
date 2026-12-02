# Locked text

Locked text is written once by its owner skill, approved by the user, stored in one file, and then pasted **character for character** into every prompt that needs it. It is the main thing that keeps a character, an outfit and a look identical across hundreds of generations.

## The registry

| Locked text | Owner skill | Created at | Stored in | Renderings |
|---|---|---|---|---|
| **Style prefix** | moodboarding | step 12 | `films/<film>/style-prefix.md` | EN video (all fields) · EN image (prose subset) · ZH video |
| **Identity descriptors** (age, build, face structure, skin, eyes, hair, marks) | character-developer | step 18 | `films/<film>/characters/<name>/brief.md` (Identity section) | EN · ZH |
| **Wardrobe locked phrase** (one per outfit, one per variable state) | costume-designer | step 15 | `films/<film>/wardrobe-bible.md` | EN · ZH (锁定短语) · Kling variant if Kling is used |
| **Voice prompt** | acting-director | step 16 | `films/<film>/characters/<name>/acting-profile.md` | EN · ZH |
| **Locked product phrase** (one per product, one per listed state: open, closed, in use) | product-lock | step 17 | `films/<film>/product/product-bible.md` | EN · ZH |
| **Brand kit facts** (brand colours in words, logo description, typeface description) | brief-intake | step 1 | `films/<film>/brief.md` (Brand kit section), from the kit in `brand/` | EN · ZH |

Brand kit facts are transcribed from what the brand supplied; they are never invented or "improved". Label text on the product is copied character for character from the product itself or the brand kit.

Not locked (rewritten per shot by its owner): the acting paragraph (acting-director adapts the master profile per scene), camera and blocking (seedance-2-pro-director, shotlist-builder), shot-specific lighting overrides.

## Rules

1. **Paste, never paraphrase.** No synonyms, no shortening, no reordering, no "small improvements". A changed word is a different instruction to the model, and drift starts there.
2. **Translate once, in the owner file.** Every Chinese (or Kling) rendering is written once, next to the English, and approved with it. Never translate locked text inside a prompt.
3. **Change it only at the source.** If locked text must change, the owner skill edits the source file, the user re-approves, and every prompt that used the old version is marked stale. Prompts never carry a local edit.
4. **A new look is a new entry.** An outfit that changes beyond its listed variable states gets a new outfit ID and a new locked phrase. It is not an edited old one.
5. **Image reference plus text, always both.** Attach the locked plate (`plates/...`) *and* paste the locked text. The image holds the specific look; the text tells the model what in the image matters. Name assets by file path, never by handle number (handles renumber per prompt).

## Assembly order

> **Where the style prefix goes.** English video prompts open with it, as the plan says ("added to the start of every prompt"). Two formats are deliberate exceptions and place it as the closing look block instead: image prompts, because Lira's templates need the camera anchor and subject first, and Chinese 提示词 blocks, because the house pattern opens with handle declarations. In every format it is pasted verbatim, once.

### Image prompt (Soul 2.0, Soul Cinema, Nano Banana Pro generation)

1. Reference roles: `Image 1: …` lines, one per attached plate, with its role (see [universal-rules.md](universal-rules.md) §7).
2. Subject and framing: what the image is (sheet, location plate, prop plate, scene still) and the camera anchor.
3. **Identity descriptors**, pasted (characters only).
4. **Wardrobe locked phrase** plus current variable-state phrases, pasted (characters only).
5. **Locked product phrase** plus its state phrase, pasted (whenever the product is in frame), with the label text in quotes exactly as the product bible gives it.
6. Scene-specific content: pose, setting elements, props, light source and direction for this image.
7. **Brand kit facts** that apply to this image (brand colours in words, logo description), pasted, only where the brief asks for brand presence in frame.
8. **Style prefix, EN image rendering**, pasted as the closing look paragraph.

Edit prompts (fix lane) don't follow this order. They use the CHANGE / PRESERVE EXACTLY template in [lira-image-prompts/references/fix-lane.md](../../lira-image-prompts/references/fix-lane.md); locked text appears in the PRESERVE list unchanged.

### Video prompt, English (Seedance, Cinema Studio)

1. **Style prefix, EN video rendering**, pasted.
2. Output settings line (duration, aspect ratio, mode, shot count).
3. Reference plan: what each Image / Video / Audio controls.
4. Spatial blocking.
5. One character anchor block per character, containing the **identity descriptors** and the **wardrobe locked phrase** plus state phrases, pasted.
6. Product anchor block (when the product is in frame): the **locked product phrase** plus state phrase, its screen position and who holds it, the product plate attached as a reference.
7. Acting paragraph per character in frame (acting-director, adapted per scene).
8. Action, camera, environment, shot-specific lighting override; **brand kit facts** where the brief asks for brand presence in frame.
9. Audio: ambience and SFX; for each speaking character, the **voice prompt** pasted in the audio/voice field, plus the line.
10. Continuity: restate the garment nouns from each locked phrase ("Mira keeps the same faded indigo handloom shirt with the frayed grandad collar throughout") and the product nouns from the product phrase.
11. Final frame.

### Video prompt, Chinese (shotlist-builder house pattern)

1. Handle declarations `@imageN (Name) — …`: each character handle contains the **identity descriptors (ZH)** and the **锁定短语** plus state phrases, pasted. The product handle contains the **locked product phrase (ZH)** plus state phrase, with label text kept in its original language in quotes.
2. Universal warnings (spatial layout, dialogue rule, shot count).
3. Shot blocks `【镜头N】`: camera, background, action, acting micro-beats. When a character speaks in a shot, paste their **voice prompt (ZH)** as `声音：…` directly before the line.
4. **Style prefix, ZH video rendering**, pasted as the `风格：` block, followed by the **brand kit facts (ZH)** where the brief asks for brand presence in frame (house technical defaults from [style-block.md](../../seedance-2-pro-director/references/style-block.md) fill only what the prefix leaves silent).
5. Background activity.
6. Continuity line restating the garment nouns from each 锁定短语 and the product nouns from the product phrase.
7. Footer (duration, aspect ratio).

### Model-specific placement notes

- **Seedance** holds a costume best when the locked phrase sits inside the character anchor (or handle) **and** the continuity line restates the garment nouns, with a costume plate attached as a reference.
- **Product shots** hold best with the product plate attached as a reference, the product phrase in its own anchor block or handle, and label text quoted exactly. Keep the product at a shot size where the label can be read when the brief requires it legible (limits in [product-lock](../../product-lock/references/product-sheet.md)).
- **Kling** (not in the current stack; kept for when it's used) responds better to a shorter locked phrase of about 15–20 words, repeated at both the start and the end of the prompt. Use the Kling variant from the wardrobe bible, never a trimmed English phrase.

## Locked-text check (before sending any prompt)

- [ ] Every locked item this prompt needs is present: style prefix, identity descriptors per character, wardrobe phrase per character, voice prompt per speaking character, product phrase whenever the product is in frame, brand kit facts where the brief requires brand presence.
- [ ] Each one matches its source file exactly (string match, including punctuation).
- [ ] The rendering matches the prompt language (EN prefix in EN prompts, ZH prefix in ZH prompts, Kling variant only for Kling).
- [ ] Variable-state phrases match the continuity sheet row for this scene.
- [ ] No silent characters carry a voice prompt.
- [ ] Label text matches the product bible character for character.

director-eye runs the same match in code at the shot-plan check ([checks/shot-plan.md](../../director-eye/checks/shot-plan.md)).
