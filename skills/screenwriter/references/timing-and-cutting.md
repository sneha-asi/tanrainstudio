# Screen time and cutting

## The basic rule

"1 page of Hollywood format ≈ 1 minute of screen" is an **average**. It works for a mixed dialogue and action script. It **doesn't** work literally for action-heavy and montage scenes.

## Scene types by speed

| Speed | Screen time | Scene types |
|---|---|---|
| Very fast | 5–15 s | montage (5–10 short action lines in a visual flow: half a page, 8–12 s on screen); establishing shots with no dialogue or action (3–5 s); match-cut transitions (2–3 s) |
| Fast | 15–45 s | action beats with short lines (a chase with one line, a single fight); cutaways back to a parallel line |
| Medium | 45 s – 1:30 | dialogue with action (2–3 lines plus a physical action); breather scenes, a moment of quiet before or after a climax |
| Long | 1:30 – 3:00 | dramatic dialogue with a turn (confrontation, confession, break-up); an action sequence (chase + fight + rescue); a complex scene with several beats |
| Very long | 3:00 – 7:00 | the climax (final fight with a moral choice, all lines converge); a big set piece with many changes of pace |

Example, 8–10 seconds:
```
INT. ARMOURY — DAY
The door OPENS.
Swords line the walls.
QUICK MONTAGE:
— A hand grabs a spear.
— A sword leaves its sheath.
— Bare feet run down a corridor.
```
Half a page, 10 seconds of screen.

## How to count screen time

Not by pages. By the beats inside each scene.

**Algorithm for one scene:**
1. **Slug line + establishing:** 3–5 s (or 0 if it's a match cut from the previous scene).
2. **Each action line separately:**
   - simple action (1 verb, 1 object): 1–2 s
   - complex action (several movements in one line): 3–5 s
   - big physical event (explosion, fall, transformation): 5–10 s
3. **Each line of dialogue:** about 150 words per minute, so 2.5 words per second.
   - short ("Go."): 1 s
   - medium ("The plan's in the sanctum, lower floor, back side, quietly."): 4–5 s
   - long (10+ words): 6–10 s
4. **Pauses and silence** count separately. "A long pause" is at least 3–5 s.
5. **Reaction shots** (no words, no big action): 2–3 s each.

Add it all up for the real screen time of the scene.

### Cross-check
If the estimate is far from your gut feeling, recount. People usually overestimate ("it's a long scene", and on screen it's 30 seconds). A good check: time a similar scene from a reference film with a stopwatch and compare.

## Short-form: 1-minute brand films

The target length comes from `brief.md`; the current maximum for brand films is **60 seconds**, end card included if requested. At this length every second is a beat:

| Budget item | Typical size |
|---|---|
| End card (logo + call to action), if requested | 2–3 s, taken from the total |
| Hook (the first shot or two), if requested | 2–3 s: the story must already be moving (hook-writer, step 5) |
| Shots | 6–12 per minute; most 3–8 s, establishing and insert shots 1–3 s |
| Scenes | 3–6; a 60-second story rarely survives more than one location change per 15 seconds |
| Voice-over or dialogue | at 2.5 words per second, 60 s holds about 150 words; leave room for breaths and pauses, so aim for 110–130 |
| Structure | the chosen framework compressed: setup in the first 10–15 s, the turn by the midpoint, resolution and call to action in the last 10 s |

**If the estimate runs long,** apply the cut plan below before locking; never solve it with faster speech. **If the brief asks for shorter versions** (e.g. 15 s and 30 s cutdowns), build each one by dropping beats in the order the cut plan gives and keeping the hook, the turn and the ending; record each version's beats in `line-timing.md`.

## Cut plan to a target length

When the user wants to "fit it into X seconds" (or the estimate exceeds `brief.md`'s length):
1. **Count the current time** per scene (table).
2. **Find the difference** between what there is and what's needed.
3. **Sort scenes by cut priority:**
   - Cut first: repetitions, parallel beats of the same thing, surplus reaction shots.
   - Cut with care: long breather scenes, extended landscape shots.
   - Don't touch: climax, reversals, recognition, key turning points.

## Typical cut points, safest first

**Safe (no loss)**
1. **Duplicated beats:** the same emotion in three scenes. Keep the strongest, delete the rest.
2. **Parallel beats:** three ram strikes, four attempts by the hero, five crowd reactions. Cut to two iterations (rule of three: show, show, payoff).
3. **Lines that duplicate action:** the hero cries and says "I'm sad". Delete the line.
4. **Transition scenes with no value turn:** the hero travels from A to B and the conversation doesn't move the plot.

**Medium (cut with care)**
5. **Long descriptions** of costumes or locations. Compress to one line.
6. **Extended actions:** the hero does three things where one would do. Keep the main one.
7. **In-scene reaction shots:** four reaction faces in a montage, cut to two.

**Risky (only if really needed)**
8. **A whole comic or emotional cutaway scene.** It may weaken the rhythm, but it saves a minute.
9. **A character's subplot.** A secondary arc can be trimmed, but not removed entirely.

**Never touch**
10. The inciting incident.
11. Reversals.
12. Recognition.
13. The crisis dilemma.
14. The climax.
15. The setup of object-mines that pay off later.

## The "remove it: does the film change?" test

Remove each scene in your head. Does anything change in the ending?
- **Yes** → the scene is needed.
- **No** → the scene is surplus. Cut without regret.
- **Only the tone or mood changes** → it's a breather scene. Cut it if you're short of minutes, but it's a loss.

## Bilingual scripts and timing

In a bilingual script (dialogue in one language with the translation in brackets underneath), **the translation doesn't count toward screen time.** Count only the spoken language. The translation is for reading, not for shooting.

A bilingual document runs 1–2 pages longer because of the translations; the real screen time is the same as the single-language version.

## `line-timing.md` (step 6 output)

Written when the script is locked. sound-designer uses it to time the scratch voiceover (step 7) and to check the radio cut; it's an estimate, and the radio cut's `cue-sheet.csv` replaces it as the timing contract once it exists (see `../../sound-designer/references/radio-cut.md`).

```markdown
# Line timing — <film> (script locked <date>)
Target length: <mm:ss> · Estimated total: <mm:ss>

| Beat ID | Scene | Type | Character | Text (spoken language only) | Words | Est. s |
|---|---|---|---|---|---|---|
| 01-01 | 1 | slug+establish | — | EXT. MOUNTAINS — DAWN | — | 4 |
| 01-02 | 1 | action | — | Three dots race over the ridge. | — | 3 |
| 01-03 | 1 | line | HERO | Go. | 1 | 1 |
| 01-04 | 1 | pause | — | (long pause) | — | 4 |
| 01-05 | 1 | reaction | GUIDE | (reaction) | — | 2 |

Scene totals: 1 = 0:14 · 2 = 0:42 · …
```

Rules:
- **Beat ID** is `<scene>-<beat>`, two digits each. The same IDs carry into `cue-sheet.csv` and the shotlist, so every shot traces back to a beat.
- **Type** is one of: `slug+establish`, `action`, `line`, `pause`, `reaction`, `montage`.
- **Est. s** uses the counting algorithm above; lines at 2.5 words per second, rounded up to the nearest second.
- Bilingual scripts list only the spoken language.
