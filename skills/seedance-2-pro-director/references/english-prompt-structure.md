# English prompt structure

How to write one English video prompt that a generative model reads as a director's storyboard, not a literary description.

## 1. The formula

Base: **Subject + Motion + Environment + Aesthetics + Camera + Audio.**

Expanded for cinema and character control, in this order:

**Style prefix → Output settings → Reference plan → Spatial map → Character anchors (identity + wardrobe + state + acting) → Motion plan → Camera plan → Environment → Aesthetics (only what the prefix leaves open) → Audio → Continuity → Final frame.**

The style prefix goes first, verbatim. Where locked text sits inside the anchors and audio is defined once in [`../../prompt-foundations/references/locked-text.md`](../../prompt-foundations/references/locked-text.md); if this file and that one ever disagree, that one wins.

Every prompt must answer seven questions:
1. Who is in the frame?
2. Where exactly are they in the frame?
3. What state and pose are they in?
4. What moves?
5. What stays locked in place?
6. How does the camera move?
7. What must be visible in the final frame?

## 2. Video-specific language

The general rules (concrete nouns, short clauses, positive phrasing) are in [`../../prompt-foundations/references/universal-rules.md`](../../prompt-foundations/references/universal-rules.md). For video, add:

- Simple present tense, one dominant instruction per sentence, standard video vocabulary.
- Explicit reference labels: Image 1, Image 2, Video 1, Audio 1.
- No contradictory style stacks, no more camera moves or actions than the shot can hold.

**Bad:** The protagonist emerges as a metaphysical embodiment of fractured destiny within an operatic neon labyrinth of existential dread.
**Better:** A young woman stands alone in the left third of a rain-soaked alley. She slowly turns her head toward a red light reflected in a puddle. Her jaw tightens; her eyes stay on the light.

**Bad:** Epic cinematic masterpiece, insanely beautiful, ultra-realistic, award-winning, hyper-detailed.
**Better:** 35mm anamorphic medium shot, slow controlled dolly-in, practical key light from screen-left, wet asphalt reflections, shallow depth of field, realistic rain physics.

## 3. Output settings

Open with the generation settings in one line: duration, aspect ratio, mode, number of shots, reference use.

> Duration: 8 seconds. Aspect ratio: 16:9. Mode: reference-to-video, Image 1 as character identity reference. One continuous shot.

> Duration: 15 seconds. Aspect ratio: 16:9. Three timed shots.

Duration comes from the shot's slot in the cue sheet, rounded up to what the model allows (limits in [`../../tool-stack/references/video-models.md`](../../tool-stack/references/video-models.md)); video-making trims to the exact slot. Aspect ratio comes from the style prefix's Technical line; otherwise 16:9 for cinema, 9:16 for vertical social. Where the platform has a parameter field for these, set it there too.

## 4. Reference discipline

Every reference gets a role. Never write "use the reference images".

> - Use Image 1 as Character A identity reference.
> - Use Image 2 as Character A costume reference.
> - Use Image 3 as the environment and lighting reference.
> - Use Image 4 as the composition reference.
> - Use Video 1 as motion reference only.
> - Use Video 2 as camera movement reference only.
> - Use Audio 1 as rhythm and atmosphere reference.

Sequential poses: *Use Image 1, Image 2 and Image 3 in this exact order as sequential pose references.*

**Hierarchy** (state it when references could conflict): Image 1 controls face and identity; Image 2 controls costume; Image 3 controls location; the text controls action, camera and mood.

**Resolve conflicts explicitly:** *The identity from Image 1 takes priority over all other references. The outfit from Image 2 replaces the outfit in Image 1. The environment from Image 3 replaces the background.*

Which plate to attach: the master identity plate for faces, the faceless anchor for wide shots (so the model takes the face from the close-up reference, not a low-resolution face in a wide), the outfit plate for costume, the location plate for the set. Reference count limits per model: tool-stack.

## 5. Frame coordinate system

Use screen geometry whenever characters or key objects are in frame.

- **Thirds:** left third / center / right third; upper third / lower third.
- **Depth:** foreground / midground / background.
- **Percentages for precision:** x = 0% left edge → 100% right edge; y = 0% top → 100% bottom; frame occupancy = share of frame height.

> Character A stands in the left third, centered around x=30%, feet near y=88%, occupying 45% of frame height. Character B stands in the right third around x=70%, slightly deeper in the midground, occupying 38% of frame height. The empty space between them stays visible in the center.

Coordinates are a strong compositional anchor, not a guarantee. Always pair them with video language: left third, over-the-shoulder, eye line, ground contact.

## 6. Character anchor block

One per character in frame. It holds:

| Field | Example content |
|---|---|
| Identity | Reference image + locked identity descriptors |
| Wardrobe | Locked phrase + current variable-state phrasing |
| Screen position | left third, x=30% |
| Depth | foreground |
| Frame occupancy | medium shot, waist up / 45% height |
| Body orientation | 3/4 turned toward screen-right |
| Pose | standing, right hand gripping the doorframe |
| State | wet hair, tense shoulders, cut on the left cheek |
| Gaze line | eyes on Character B |
| Contact points | both feet planted on wet asphalt |
| Acting | the acting-director paragraph for this shot |
| Lock | what stays identical throughout |

> **Character A anchor:** The woman from Image 1 stays locked in the left third, centered around x=32%, in the foreground, medium shot from the waist up. She stands still with both feet planted, shoulders tense, body turned 3/4 toward screen-right, eyes on Character B. [locked wardrobe phrase]. Her face, hair, costume, proportions and silhouette stay identical throughout.

## 7. Spatial relationship locks

With two or more characters, always state:

- **Distance**: close / medium / far, or meters.
- **Depth separation**: same plane, or B slightly behind.
- **Eyeline**: who looks at whom.
- **Screen direction**: A faces screen-right, B faces screen-left.
- **Crossing rule**: whether anyone may cross positions.
- **Occlusion**: whether one may block another.
- **Negative space**: what empty space must stay.

> Character A remains on the left side of the frame; Character B remains on the right. The center stays open as negative space. A faces screen-right toward B; B faces screen-left toward A. B stays slightly deeper in the midground. Neither crosses the central vertical axis.

These come straight from the approved top-down blocking ([`../../shotlist-builder/references/spatial-blocking.md`](../../shotlist-builder/references/spatial-blocking.md)). If the blocking changes, redraw it first, then rewrite this block.

## 8. State locks

Position alone isn't enough. Lock the state: posture, costume state, hair, injuries or makeup, wet or dry, object in hand, physical condition, gaze direction, body tension.

> Character A keeps standing in the left third, keeps her right hand gripping the doorframe and keeps looking up toward the light; her hair stays wet and flattened against her forehead.

Damage and state come from the continuity sheet and carry forward; they never heal between shots.

## 9. Grounding and contact points

Stop floating and drifting by naming physical contact:

- Feet planted on wet asphalt; boots stay on the same ground marks.
- Back pressed against the wall; left hand resting on the table.
- Knees on the floor; right hand gripping the railing.
- The shadow stays attached to the feet and matches the key light direction.

## 10. Motion hierarchy

Keep four layers separate:

1. **Subject motion**: character or object movement.
2. **Internal motion**: micro-expression, breath, hair, fabric, hands.
3. **Camera motion**: dolly, track, pan, tilt, crane, orbit, handheld.
4. **Environmental motion**: rain, smoke, sparks, crowd, vehicles, particles.

Character stays in place: *Character A remains physically stationary. Only her eyes, breath, hair and coat fabric move. Her feet stay on their marks.*

Camera moves, characters anchored: *The camera slowly dollies in while both characters keep their screen positions: A in the left third, B in the right third.*

## 11. Camera and composition

Always specify:

| Element | Options |
|---|---|
| Shot size | extreme wide, wide, medium, close-up, extreme close-up |
| Angle | eye level, low, high, overhead, POV, over-the-shoulder |
| Lens | 24mm wide, 35mm, 50mm, 85mm portrait, anamorphic |
| Movement | locked-off, slow dolly-in, lateral track, crane up, orbit, handheld |
| Focus | shallow depth of field, rack focus, deep focus |
| Composition | rule of thirds, symmetry, negative space, leading lines, frame within frame |

Movement, lens and duration are chosen by the focal character's emotion: [camera-emotion.md](camera-emotion.md).

The camera move must be compatible with the blocking.

**Bad:** The camera circles around both characters.
**Better:** The camera performs a very slow 10-degree dolly-in from a fixed frontal angle, keeping A in the left third and B in the right third throughout.

**Bad:** Dynamic handheld camera.
**Better:** Subtle handheld tension without changing the composition: A stays left third, B stays right third, the central negative space stays visible.

## 12. Negative → positive rewrites (video)

| Instead of | Write |
|---|---|
| Don't move from the left | Character A remains anchored in the left third throughout, both feet on the same floor marks. |
| No face change | Character A keeps the same face, hairstyle, costume, body proportions and silhouette throughout. |
| Don't switch places | A remains on the left side and B on the right; they never cross the central vertical axis. |
| No drifting | Her boots stay on the same ground contact points; only the head, eyes, breath and fabric move. |
| No extra people | The frame contains only Character A and Character B in the specified positions. |
| No blur | The subject stays sharply focused; motion blur appears only on the fast rain and background lights. |
| No random cuts | One continuous shot with uninterrupted camera movement and no scene change. |
| No random camera movement | The camera performs a slow controlled dolly-in from a fixed frontal angle, preserving the composition. |

## 13. Complexity limits

One shot = one main idea, one main action, one main camera strategy. If a request has more than **2 strong actions, 2 camera moves, 3 important characters, 1 complex VFX event or 1 major location change**, split it.

| Length | Holds |
|---|---|
| 4–8 s | one strong action |
| 8–12 s | one action plus a reveal |
| 12–15 s | two or three simple beats |
| Complex fight, chase, transformation | several prompts |

Each block gets its own spatial map and anchors. Prefer clear hierarchy over long description, physical instructions over mood words, stable blocking over chaotic movement, a specific final frame over a vague ending.

## 14. Enriching a thin request

If a request is thin ("a guy in a room, he's angry"), don't stall on questions you can answer with production craft. Fill in shot size, position, pose, contact points, light motivation, camera move, sound and final frame. Never add details that change the meaning, and never invent the look: palette, period, texture and mood come from the style prefix. If there's no style prefix, say so and keep the look neutral.

Production defaults when nothing upstream decides:

| Element | Default |
|---|---|
| Aspect ratio | 16:9 |
| Duration | 8 s for one strong action |
| Camera | slow controlled dolly-in or locked-off |
| Lens | 35mm or 50mm; 85mm only for a close-up |
| Light | motivated practical light (house default: [style-block.md](style-block.md)) |
| Action | one clear physical action |
| Sound | subtle ambience and one meaningful effect |
| Final frame | a clear emotional endpoint |

"Make it perfect" means stricter structure: one continuous shot, stable blocking, exact positions, contact points, clear final frame. "Blockbuster style" is never written as a style; translate it into production design scale, motivated light, practical atmosphere, lens, camera move and physical stakes.

## 15. Templates

### Multi-character

> [Style prefix, verbatim]
>
> Duration: [x] seconds. Aspect ratio: [x]. [One continuous shot / x timed shots]. [Reference plan.]
>
> **Spatial blocking:** Character A stands in [screen position], [depth], occupying [frame size]. Character B stands in [screen position], [depth], occupying [frame size]. They stay separated by [negative space / object / distance]. A faces [direction]; B faces [direction]. They never swap positions or cross the center line.
>
> **Character A anchor:** [identity, wardrobe locked phrase, pose, state, gaze, contact points, lock]. [Acting paragraph.]
>
> **Character B anchor:** [same fields]. [Acting paragraph.]
>
> **Action:** [one dominant action]. A [motion]. B [motion or stillness]. Only [allowed micro-motions] change.
>
> **Camera:** [shot size], [angle], [lens], [movement], preserving the spatial blocking. [Focus behavior.]
>
> **Environment:** [location from the plate, time, weather, atmosphere].
>
> **Aesthetics:** [only what the style prefix leaves open].
>
> **Audio:** [ambience, effects, dialogue with voice prompt, music or silence].
>
> **Continuity:** A remains [position/state]. B remains [position/state]. Their distance, screen sides, costumes, silhouettes and gaze directions stay consistent.
>
> **Final frame:** [specific final composition].

### Single character

> [Style prefix, verbatim]
>
> Duration: [x] seconds. Aspect ratio: [x]. One continuous shot. [Reference plan.]
>
> The character from Image 1 is anchored in [left third / center / right third], centered around x=[n]%, feet near the lower edge. They occupy [size] and stay in the [foreground / midground / background]. [Wardrobe locked phrase.]
>
> The pose is locked: [standing / kneeling / seated / leaning], [hand placement], [contact points], [orientation], [gaze], [state]. [Acting paragraph.]
>
> **Action:** [one clear action], keeping [fixed body position]. Only [allowed movements] move subtly.
>
> **Camera:** [plan], preserving the character's screen position and frame occupancy.
>
> **Environment:** [location, atmosphere, light motivation].
>
> **Continuity:** Identity, face, hair, costume, proportions, silhouette, pose and screen position stay consistent throughout.
>
> **Final frame:** [specific final composition].

## 16. Self-repair before delivering

| Problem | Repair |
|---|---|
| Too poetic | Rewrite as physical visual instructions. |
| Overloaded | Split into timed shots or separate prompts. |
| Character might drift | Add screen position, depth, contact points and a state lock. |
| Characters might swap | Add the left/right lock, central-axis rule and crossing rule. |
| Camera might break the composition | Reduce the move; add "preserving the spatial blocking". |
| Style conflict | Keep the style prefix as the only visual anchor; remove anything that contradicts it. |
| Text might break | Shorten it, simplify the words, set position and font ([text-and-audio.md](text-and-audio.md)). |
| Action too complex | Keep one dominant action; push the rest to the next shot. |

## 17. Pre-send QA

1. Style prefix present, verbatim, first?
2. Subject and motion stated?
3. Every character: screen position, depth layer, pose, state, gaze, contact points?
4. Every character's identity descriptors and wardrobe locked phrase verbatim?
5. Every speaking character's voice prompt verbatim; none for silent characters?
6. With several characters, swapping and crossing ruled out?
7. Subject motion and camera motion separated?
8. Camera move compatible with the composition, and matched to the focal character's emotion?
9. Every reference has a role?
10. Continuity lock present?
11. Final frame stated?
12. Not overloaded (complexity limits)?

Anything missing: fill it with the strongest directorial logic rather than asking, unless it's creative content that belongs to the user.

## 18. Worked example: two characters

> [Style prefix, verbatim]
>
> Duration: 8 seconds. Aspect ratio: 16:9. One continuous shot. Use Image 1 as Character A identity reference. Use Image 2 as the alley location reference.
>
> **Spatial blocking:** Character A, the woman from Image 1, stands anchored in the left third around x=30%, foreground, medium shot from the waist up. Character B, the masked man, stands in the right third around x=72%, midground, slightly farther from camera. The center stays open as tense negative space. A faces screen-right toward B; B faces screen-left toward A. They never swap sides, cross the center line or change depth layers.
>
> **Character A anchor:** The woman from Image 1 keeps the same face, hairstyle, black coat, proportions and silhouette. Both feet stay planted on the wet asphalt, shoulders tense, right hand gripping the doorframe, eyes on B. Only her breath, hair strands and coat fabric move.
>
> **Character B anchor:** The masked man stays upright and still in the right third, holding a silver briefcase at thigh level in his right hand. His mask, posture, briefcase and screen position stay stable throughout.
>
> **Action:** A slowly tightens her grip on the doorframe and takes one shallow breath. B doesn't approach; he only tilts his head slightly, creating threat without changing position.
>
> **Camera:** Medium 35mm anamorphic shot, eye level, slow controlled dolly-in from a fixed frontal angle, keeping A in the left third and B in the right third. Shallow depth of field, rack focus from A's hand to B's mask.
>
> **Environment:** Rain-soaked alley at night, wet asphalt reflections, steam rising from a vent in the background.
>
> **Audio:** Rain on metal, distant city hum, the briefcase latch clicking softly, no music.
>
> **Continuity:** A stays left foreground; B stays right midground. Distance, screen sides, costumes, silhouettes, gaze directions and poses stay consistent.
>
> **Final frame:** The camera holds on the negative space between them, A's hand sharp in the foreground, B's mask soft in the right midground.

The example has no Aesthetics line because the style prefix at the top supplies the look.
