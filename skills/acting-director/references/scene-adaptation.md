# Scene adaptation — the performance layer of each shot (step 24)

The master profile is who the character **is**. For each shot, you **rewrite** it into the moment. You never paste it.

## 1. Find the scene's engine first

For each character in frame, before any writing:

| Question | Answer as |
|---|---|
| Objective | A verb aimed at a partner, *in this shot* |
| Obstacle and stakes | What's in the way; what happens if they fail |
| Tactics | One verb per beat; the tactic changes when it fails |
| Beats | 2–4 changes inside the shot, each with a visible marker |
| Business | What the hands are doing; where the business stops |
| Distance | From the approved blocking; does it change, and who changes it? |

Then make each beat visible on the body with [physical-cues.md](physical-cues.md).

## 2. Rewrite the profile into the moment

1. **Present characters only.** One acting paragraph per character actually in the shot. No character in frame, no paragraph.
2. **Keep the constant core.** Identity, vocal profile, signature tics, eye life and the emotional through-line stay the same in every scene. That's what holds the character together across cuts. Never contradict the master.
3. **Re-express for this scene.** Select, emphasise, modify or drop behaviours to fit the posture (seated, standing, running, hiding), the action and beat, the emotional state and the time of day.
4. **Transform, don't delete.** A behaviour that physically can't happen here is converted, not removed. A restless pacer slumped on a sofa keeps the same nervous engine, displaced into micro-sway, wrist-flicks and paper-tearing. The energy is constant; its outlet changes.
5. **One flowing paragraph**, in the character's register. No bullets, headers or "dial" lines inside the prompt.
6. **Lead with the character's reference tag** (e.g. `@image1` or "the woman from Image 1") so the model binds the acting to the right person. Handle numbering is set by the prompt writer.
7. **Voice prompt verbatim** if the character speaks in this shot; omit it if they don't.

## 3. States, not transitions

Video models fail transitions and nail states (the general rule is in [../../prompt-foundations/references/universal-rules.md](../../prompt-foundations/references/universal-rules.md)). For acting this means: describe characters already *in* the action — mid-throw, mid-punch, mid-pace, mid-argument — not the process of getting there. "Reaches into the bag, pulls out, winds up" collapses; "mid-throw, arm extended" lands. Chain states beat by beat instead of narrating continuous processes.

## 4. Ensemble and space

- **Group reactions travel in a wave, never in sync.** One person gets it first, the second a beat later, the third not at all. Stagger visible reactions by **0.3–0.5 s** and vary their strength. Simultaneous identical reactions read as fake, unless a deliberate comic sync is the point.
- **Listeners are never static,** even out of focus. Write where their head and gaze point, their small shoulder and head movements, and how they react to key moments, staggered as above. A character speaking from the blurred background still shows breath before words and a head angled toward whoever they address.
- **The reaction is worth more than the action.** After every event, the most valuable frame is the face of the person who saw it.
- **Freeze at the threat.** Constant ensemble micro-movement — shifting weight, gesturing, leaning — and at the key threat everything **stops**. Bustle to stillness is punctuation.
- **Movement is motivation.** Nobody crosses a room without an impulse toward or away from something. Strong motivated events: closing in (escalation), turning one's back (dismissal or hiding the face), standing while the other sits (dominance grab), sitting down mid-conflict (paradoxical power), stopping in the doorway (the threshold is the decision point), starting to pack (ultimatum by body).
- **The strong are still and quiet; the weak fidget and shout.** Danger is played not by the dangerous one but by the tension of everyone around them. **Threat without wind-up**: no menacing pauses, no slow-motion turns; in a truthful world violence arrives unannounced.
- **Degradation accumulates.** If a character is worn down across the story, carry it in the body cumulatively — greyer, heavier, slower reactions — never resetting between scenes. Match the state sheets from character-developer.

## 5. Shot size changes how much you write

The tighter the shot, the less movement: on a close-up, only the eyes and the thought. Active mimicry on a close-up is overacting (see the atlas in [quality-control.md](quality-control.md)). On a wide, the body, distance and business carry the scene; facial detail won't read.

## 6. Chinese prompts

When the shot is part of shotlist-builder's Chinese prompt set, render each character's adapted paragraph into Chinese **once per scene** and reuse it for every prompt in that scene, adjusting only the beats that change. Keep the prompt-ready Chinese cue lines from [physical-cues.md](physical-cues.md) as written. Where the performance sits inside the Chinese prompt (the 动作 and 微表演细节 blocks) is set by [../../seedance-2-pro-director/references/chinese-prompt-patterns.md](../../seedance-2-pro-director/references/chinese-prompt-patterns.md).
