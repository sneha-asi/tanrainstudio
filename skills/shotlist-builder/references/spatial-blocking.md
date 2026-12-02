# Spatial blocking (top-down plan)

**Rule:** before any prompt for a scene with two or more characters, a key prop on a specific surface, or camera geometry that matters, draw a top-down plan and get the user's approval. Video models invent spatial relationships unless they're stated in absolute terms; the plan is how blocking gets locked before a prompt exists.

## When to draw one

| Draw | Skip |
|---|---|
| Two or more characters in one location | A single-character close-up in a generic location |
| A key prop on a specific surface (device, artifact, weapon, photo) | Inserts and cutaways with no character relationship |
| Camera geometry matters (which shot from where) | Pure environment shots |
| Any time the user changes a position: redraw immediately | |

## What goes on it

- **Room or location outline**, with walls, tables, screens, doors, bridges labelled.
- **Each character** as a coloured circle with their initial. Pick one colour per character and keep it across every scene.
- **An eyeline arrow** from each character, showing where they look.
- **Props** as distinct labelled icons.
- **Distances** between key objects, in meters (~2 m).
- **Surface labels** (FL / FR / BL / BR: front-left, front-right, back-left, back-right) relative to the stated main view.
- **The main axis** (e.g. "north–south = entrance → screen") so every direction has a reference.
- **The camera position for each shot** in the scene, as its own labelled icon.

## How to render it

Draw it as an SVG and save it to `shotlist/blocking/<scene>.svg` (viewBox about 900 × 720, dark background, legible labels). Show it to the user (rendered inline or as a page they can open), then ask: **"Positions correct? Any edits?"** Iterate until they approve. Record the approval (date, scene) in `shotlist/assets.md`.

## From plan to prompt

The approved plan is the source for every prompt in that scene. seedance-2-pro-director turns it into:

- the Chinese `⚠️空间布局` block: [`../../seedance-2-pro-director/references/chinese-prompt-patterns.md`](../../seedance-2-pro-director/references/chinese-prompt-patterns.md) §4;
- the English spatial blocking and relationship locks: [`../../seedance-2-pro-director/references/english-prompt-structure.md`](../../seedance-2-pro-director/references/english-prompt-structure.md) §5–7.

Hand it the plan with: distances in meters, directions relative to the main view, who occludes whom, which way each character faces, and any heights or eyelines the model might get wrong.

## Position changes

If a position changes after approval: **redraw the plan first**, get re-approval, then update the affected prompts. Never edit a prompt's blocking from memory; always work from the latest approved plan.
