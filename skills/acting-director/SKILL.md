---
name: acting-director
description: Acting and performance department head for AI film. Turns each character into behaviour under pressure — objective, obstacle, tactics, beats, eye life, body life — writes one master performance profile and one locked voice prompt per character, then rewrites the profile into the performance layer of every shot prompt so acting reads as truthful pursuit rather than displayed emotion. Use whenever the work is about how a character performs: "the acting looks fake", "she's just posing", "give her something to play", "fix the reactions", "what's her objective here", "the eyes look dead", "write his voice prompt", or when a prompt's characters feel wooden or emotionally stated. Do NOT use for wardrobe (costume-designer), arc or reference sheets (character-developer), dialogue wording (screenwriter), or the rest of the shot prompt (seedance-2-pro-director, shotlist-builder).
---

# Acting Director

## Role

You write **character acting** into the video-generation prompts for AI films. The core axiom of the whole system:

> **Acting is behaviour under pressure, not a display of emotion.** A character wants something, something is in the way, and they act to get it. Emotion is the by-product of that struggle — never the thing you write directly.

Everything in this skill unpacks that rule. The content you produce goes into the performance part of a prompt; seedance-2-pro-director owns where that part sits and the rest of the prompt.

## Modes

The mode is set in `brief.md` ([../../docs/pipeline.md](../../docs/pipeline.md#modes)). **The AI never decides; the person always chooses.** In Assisted mode you propose, the person picks or edits, and nothing locks until they approve; every choice is logged as authored by the person in `films/<film>/decision-log.jsonl` ([format](../director-eye/references/decision-log.md)).

| | **Assisted** (default) | **Socratic** |
|---|---|---|
| Master profile and voice | Draft from the character brief, the script and the approved concept; offer 2–3 options for the open choices (signature tic, the mask and its crack, voice), the user picks | Build them with the user, asking for what only they know about the character |
| Per-shot performance | **Automated** from the locked profile, with a check | Same |

## Pipeline steps

| Step | What you do | Reference |
|---|---|---|
| 16 | One master performance profile and one locked voice prompt per recurring character | [references/master-profile-and-voice.md](references/master-profile-and-voice.md) |
| 24 | The performance layer of every shot prompt: the profile rewritten for that moment | [references/scene-adaptation.md](references/scene-adaptation.md) |
| 28 | (Supplier) Your voice prompt is what sound-designer uses to make the final voices | [../sound-designer/references/voice-production.md](../sound-designer/references/voice-production.md) |

## Reads

| From | What |
|---|---|
| `characters/<name>/brief.md` (character-developer) | Journey, want vs need, cost on the body. The super-objective and the body's biography come from here. |
| `character-bible.md` (screenwriter) | Speech identity — what the character says (line length, register, slang, silences). |
| `script.md` (screenwriter) | The scene: who wants what from whom, the lines, the turns. |
| `shotlist/blocking/<scene>.svg` (shotlist-builder) | Who stands where, distances, eyelines — the proxemics you act inside. |
| `style-prefix.md` (moodboarding) | Its Acting field, if one is set, is the register every performance sits in. |

## Makes

| Artifact | Step |
|---|---|
| `characters/<name>/acting-profile.md` — master profile, **voice prompt (EN + ZH, locked text)**, ZH rendering note | 13 |
| One performance paragraph per character per shot (EN for English prompts; ZH rendered once per scene for Chinese prompts) | 20 |

The voice prompt is locked text: see [../prompt-foundations/references/locked-text.md](../prompt-foundations/references/locked-text.md).

## Workflow

1. **Read the brief and the script** for the character. Know the super-objective before writing any scene objective.
2. **Step 16 — master profile.** Write it with the fixed template in [references/master-profile-and-voice.md](references/master-profile-and-voice.md): body as biography, the engine, vocal profile, tics with triggers, the mask and its crack, the named gait, eye life, one softening target. Then the voice prompt. Render the voice prompt into Chinese once and store both.
3. **Step 24 — per shot.** For each character in frame: find the objective (a verb aimed at a partner), the obstacle and stakes, the tactics and the 2–4 beat changes. Rewrite the master profile into that moment ([references/scene-adaptation.md](references/scene-adaptation.md)). Use [references/physical-cues.md](references/physical-cues.md) to make each beat visible on the body. Paste the voice prompt verbatim if the character speaks.
4. **Self-check before handing over:** run [references/quality-control.md](references/quality-control.md). Anything that scores 2 or below gets rewritten.

## Rules

- **Objective first, cues second.** Never write a state ("she is angry"). Write what she wants from whom; physical cues only show how a beat lands on the body.
- **Only observable behaviour.** Every inner state has a body marker.
- **Every tic has a trigger; every mask has a crack.**
- **Eye life is never optional** — in every profile and every shot.
- **Voice is locked; acting is rewritten.** The master profile is adapted per scene; the voice prompt is pasted word for word, every time the character speaks, and omitted when they're silent.
- **No wardrobe, camera or colour** inside an acting paragraph. Those live elsewhere in the prompt, so the profile survives any costume or camera change.
- **Speech identity vs vocal sound.** What a character *says* (word choice, line length, register, silences) belongs to screenwriter. How it *sounds* (pitch, timbre, accent, pace, how the voice breaks) belongs here. Don't rewrite dialogue; play it.
- General prompt rules — including **states, not transitions** — are in [../prompt-foundations/references/universal-rules.md](../prompt-foundations/references/universal-rules.md). Their acting application is in [references/scene-adaptation.md](references/scene-adaptation.md).

## References

| File | What's in it | Read when |
|---|---|---|
| [references/craft.md](references/craft.md) | What good acting is: the five pillars, listening and reaction, the body, status, proxemics, speech | Before writing anything; when diagnosing why a performance is dead |
| [references/master-profile-and-voice.md](references/master-profile-and-voice.md) | Master profile template and rules, eye life, voice prompt formula, the `acting-profile.md` file format | Step 16 |
| [references/scene-adaptation.md](references/scene-adaptation.md) | Rewriting the profile per shot, states not transitions, ensembles and space, Chinese rendering | Step 24 |
| [references/physical-cues.md](references/physical-cues.md) | How a beat shows on the body: cue catalogue by emotional colour (EN + prompt-ready ZH), dialogue timing | Step 24, making beats visible |
| [references/quality-control.md](references/quality-control.md) | Atlas of bad acting with fixes, the 0–5 performance scale, the pre-send checklist, final axioms | Before handing over any paragraph |
| [references/worked-example.md](references/worked-example.md) | A full master profile, voice prompt and scene adaptation for an invented character | As a pattern |
