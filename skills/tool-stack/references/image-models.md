# Image generation models (Higgsfield)

Facts only. How to write prompts for these models: [lira-image-prompts](../../lira-image-prompts/SKILL.md). Character sheet templates: [character-developer/references/sheet-templates.md](../../character-developer/references/sheet-templates.md).

## Summary

| Model | Use for | Quality | Aspect ratios | References | Identity lock |
|---|---|---|---|---|---|
| **Soul 2.0** | Characters: identity sheets, outfit and state sheets, portraits, fashion and editorial | 1.5k / 2k | 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3 — **no 21:9** | 1 image | Soul ID |
| **Soul Cinema** | Locations, environments, establishing stills, cinematic frames, keyframes for video | 1.5k / 2k | 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, **21:9** | 1 image | Soul ID (place a locked character into a cinematic scene) |
| **Cinema Studio AI Cast** | A complete character reference sheet, automatically | Set in its UI | Set in its UI | Set in its UI | Produces the anchor; lock it afterwards |

## Higgsfield Soul 2.0

- **Built for:** realistic people. Casting sheets, portraits, fashion and editorial, UGC.
- **Soul ID** is the platform's identity lock: the same face from generation to generation. Prose descriptors only reinforce it; they never carry identity on their own.
- **No 21:9.** A widescreen frame that contains a character goes to Soul Cinema with the character's Soul ID.
- **Prompt behaviour:** responds to compact natural prose and photographic anchors ("studio photographs", "film character sheet", directional light). Certain phrases push it toward illustration; see [lira-image-prompts/references/anti-fail-rules.md](../../lira-image-prompts/references/anti-fail-rules.md).

## Higgsfield Soul Cinema

- **Built for:** cinema-grade stills: locations, establishing frames, film stills, concept frames, era-specific looks.
- **Strengths:** film texture and natural grain by default, light and shadow, skin and fabric. Performs best on close-ups and mood-driven scenes. Its frames work well as keyframes for video generation.
- **Grain is native.** It already carries film texture, so prompts need only one technical register line, not a stack of grain words.
- **21:9 available:** cinemascope location plates are made here.
- **Hardest thing to control:** the camera position in location plates. Simple, literal camera wording works better than abstract jargon (details in Lira's location template).

## Higgsfield Cinema Studio AI Cast

- **Builds a character reference sheet automatically**: a consistent cinematic character, without a hand-written prompt.
- Standalone tool on Higgsfield. All parameters are set in its UI; no prompt from Lira or character-developer is needed.
- **When to use:** the fast path to the master identity sheet (step 18). Use the prompted Soul 2.0 sheet instead when full control over panels, wardrobe and background is needed.
- After a run lands, save it as a reusable reference element so every downstream sheet inherits that face instead of re-rolling it.

## Platform parameters checklist (set in the UI, never in the prompt)

| Parameter | Typical values |
|---|---|
| Aspect ratio | **16:9 default** for character sheets, locations and frames · 21:9 cinemascope only if the film sets it (Soul Cinema only; Soul 2.0 has no 21:9) · 1:1 props (3:4 for tall props) · 3:4 or 2:3 portraits · 9:16 vertical |
| Quality | 2k for plates (Soul models top out at 2k) |
| Soul ID | Set for every character plate after the master is locked |
| Reference image | The one locked plate this generation must match |
