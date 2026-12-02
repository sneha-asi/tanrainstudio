# Establishing shots (Higgsfield Cinema Studio)

The routing sends opening and establishing shots to **Higgsfield Cinema Studio**, and action and dialogue shots to Seedance (routing table: [`../../tool-stack/SKILL.md`](../../tool-stack/SKILL.md)). This file covers how to write the establishing shot. Cinema Studio's own settings and limits are in [`../../tool-stack/references/video-models.md`](../../tool-stack/references/video-models.md).

> **Harness v1 makes establishing shots with Seedance 2.0**, using the craft below. Cinema Studio joins as the routing target once it passes the build's smoke test (milestone M6); its interface-specific settings are recorded then in [tool-stack](../../tool-stack/references/video-models.md).

## What an establishing shot does

It tells the audience where they are and what the place feels like, before anyone acts in it. In this pipeline it also shows the location plate in motion for the first time, so it has to match that plate exactly.

## Structure

Same discipline as any shot ([english-prompt-structure.md](english-prompt-structure.md)), with the weight moved from characters to space:

1. **Style prefix**, verbatim.
2. **Output settings**: duration from the cue sheet, aspect ratio from the prefix.
3. **Reference**: the location plate as the environment reference, with its role stated. If the plate has several views, say which one this shot starts from.
4. **Camera anchor first.** Position, height and angle in plain words: *wide shot from the far end of the street at head height, looking down its length*. Simple wording beats jargon.
5. **One camera move**, physical (crane up, slow track, push-in, locked-off), with its distance or speed, chosen for the scene's feeling ([camera-emotion.md](camera-emotion.md)).
6. **Location identity**: the architecture and key elements from the plate, receding into depth.
7. **Light**: source, direction, temperature, time of day, as the prefix and scene allow.
8. **Environmental motion**: what moves in the space (weather, traffic, crowd, water, smoke), or what stays still. A populated place is never empty.
9. **Characters, if any**: small in frame, with a screen position and depth. Use the faceless anchor as their reference so no low-resolution face gets copied.
10. **Final frame**: the composition the shot lands on, ideally the one the next shot cuts from.

## Rules

- **The plate is the truth.** Architecture, layout, palette and props match the locked location plate; nothing new is invented.
- **Don't reach for the "impressive version".** No famous-postcard framing the moodboard didn't choose; the world board decides how this place is seen.
- **Split-second establishing flashes** (0.3–0.5 s before a hard cut) are a different thing: they live inside a Seedance multi-shot prompt ([camera-emotion.md](camera-emotion.md) §6).

## Template

> [Style prefix, verbatim]
>
> Duration: [x] seconds. Aspect ratio: [x]. One continuous shot. Use Image 1 as the location reference, starting from its [view].
>
> **Camera:** [camera anchor: position, height, angle]. [One move with distance or speed]. [Lens if the platform takes it in the prompt.]
>
> **Location:** [architecture and key elements, foreground to background, as in the plate].
>
> **Light:** [source, direction, temperature, time of day].
>
> **Motion in the space:** [weather, crowd, traffic, water], or [what stays still].
>
> **Characters:** [none] / [Character A, small in the lower right third, walking away from camera, faceless anchor as reference].
>
> **Final frame:** [the composition the shot ends on].
