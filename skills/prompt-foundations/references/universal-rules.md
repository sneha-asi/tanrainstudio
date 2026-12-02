# Universal prompt rules

Every image and video prompt in the pipeline follows these. Model-specific craft lives in [lira-image-prompts](../../lira-image-prompts/SKILL.md) (images) and [seedance-2-pro-director](../../seedance-2-pro-director/SKILL.md) (video). Model facts live in [tool-stack](../../tool-stack/SKILL.md).

## 1. Concrete, physical language

Generation models follow physical, spatial and photographic logic. They don't follow mood words.

- Plain visual nouns, clear action verbs, simple present tense, short clauses, one main instruction per sentence.
- Name real materials with their finish ("board-formed concrete", "oxidized copper verdigris"), real light sources with direction and quality ("single overhead key light, soft falloff"), real camera language (shot size, angle, lens, movement).
- No empty quality words: *epic, beautiful, stunning, masterpiece, award-winning, ultra-realistic, 4k, trending*. They do nothing, and they push the model toward its generic "impressive" output.
- No metaphors that can't be filmed. "A metaphysical embodiment of fractured destiny" gives the model nothing to draw.

| Instead of | Write |
|---|---|
| Epic cinematic masterpiece, insanely beautiful, hyper-detailed | 35mm medium shot, slow dolly-in, practical key light from screen-left, wet asphalt reflections, shallow depth of field |
| Dramatic lighting | Single hard key from a high window camera-left, 4:1 ratio, deep shadow side |

## 2. Say what you want, not what you don't

None of the models in the stack has a negative-prompt parameter. A "no X" in prose puts X into the model's head.

- **Generation prompts:** describe the wanted state positively. Clean skin → "clean dry skin", not "no acne". Empty street → "empty deserted street, still air", not "no people". Never stack failure-mode negatives ("not cartoon, not anime, not 3D").
- **Exception, edit prompts** (Nano Banana Pro, Seedream 4.5, GPT Image 2): removal is a valid operation ("Remove the lamppost"), but always say what fills the gap ("continuous brick wall behind it").
- **Exception, Chinese video prompts:** the house pattern uses explicit `禁…` lines (forbid lists) for known failure modes. That pattern is deliberate and stays; see [seedance-2-pro-director](../../seedance-2-pro-director/references/chinese-prompt-patterns.md). Every forbid still sits next to the positive instruction it protects.

## 3. States, not transitions

Video models render states well and transitions badly. Describe the character already in the action: "mid-throw, arm extended", not "reaches into the bag, pulls out the stone, winds up". Chain states beat by beat instead of narrating a continuous process. The same applies to image prompts: describe the frozen moment, not the movement into it.

## 4. Platform parameters stay out of the prose

Aspect ratio, resolution, quality, duration controls, seed and Soul ID are set in the tool's UI or API call, never written as prompt text. No `--ar`, no "16:9", no "4K" inside the prose. Composition words ("wide panoramic frame", "vertical full-body framing") are fine.

Exception: Seedance prompts open with an output-settings line (duration, aspect ratio, mode, shot count) and the Chinese house pattern closes with a footer (`15秒。21:9。`). That's the model's expected structure, documented in [seedance-2-pro-director](../../seedance-2-pro-director/SKILL.md), not a parameter leak.

## 5. Real people, brands and IP

- Never put a real, named person in a prompt, a filename or a caption. Translate a reference into features: face shape, build, age, era, energy. (Likeness risk is checked by [director-eye](../../director-eye/checks/plates.md).)
- Nothing branded may appear in frame: no logos, product names, or characters from someone else's IP. State the clean version positively: "plain unbranded garments", "blank matte packaging".
- Camera and film-stock names that describe how the image is captured ("ARRI Alexa look", "Kodak Vision3 250D grain") are allowed. They describe a look, they don't put a brand in the frame.
- No cinematographer or director names as style defaults. A named influence enters a prompt only if the user locked it as a creative parent in moodboarding, and then only through the style prefix.

## 6. In-frame text

Any text that must appear in the image or video: give the exact words in quotes, plus font style, weight, colour and position. Keep it short and in common words. "Add a sign" smears; `Write "OPEN" in bold red serif on the shop sign, top-left` holds. Video-specific text templates (slogans, subtitles, speech bubbles) are in [seedance-2-pro-director/references/text-and-audio.md](../../seedance-2-pro-director/references/text-and-audio.md).

## 7. Every reference gets a role

When images, video or audio are attached, say what each one controls. Never "use the reference images".

> Image 1 controls face and identity. Image 2 controls costume. Image 3 controls the location and light. Video 1 controls camera movement only.

If references conflict, say which wins: "The identity from Image 1 takes priority over all other references." Reference handles renumber per prompt, so the project always names assets by file name (for example `plates/characters/mira/master.png`), never by handle number.

## 8. Density, not length

One prompt carries one main idea: one dominant action, one camera strategy, one location. Past that, extra clauses dilute attention and details drop out.

| Prompt type | Target |
|---|---|
| Image generation (Soul 2.0, Soul Cinema) | 80–150 words; hard ceiling ~1,500–2,000 characters |
| Image edit | As short as the change allows; the PRESERVE list can be long |
| Seedance, English | Dense but complete; split the shot if it holds more than 2 strong actions, 2 camera moves, 3 important characters, 1 complex VFX event or 1 location change |
| Seedance, Chinese house pattern | ~150 characters for a simple insert up to ~2,000+ for a 7-beat reaction shot; ~2,500 is the practical maximum per prompt |

When a prompt must be trimmed, cut prose and repeated adjectives first. Never cut locked text, identity descriptors, background spec or per-panel framing: those are what hold consistency.

## 9. Composition default

Write "rule of thirds" (or a specific thirds placement) into every image and video prompt, **except character sheets**, which are centred studio panels.

## 10. Consistency is carried by references, not prose alone

Prose describes a type; only a reference image or a platform identity lock (Soul ID, a saved reference element) holds a specific face. Always attach the locked plate *and* restate the locked descriptors in prose: belt and braces. See [locked-text.md](locked-text.md).
