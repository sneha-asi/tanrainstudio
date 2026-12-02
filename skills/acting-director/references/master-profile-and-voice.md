# Master profile and voice prompt (step 16)

Every recurring character gets **one** master profile, the permanent source of truth about how they act, and **one** voice prompt, their permanent vocal identity. Both are saved in `characters/<name>/acting-profile.md`.

## 1. The master profile

Written once, then rewritten for each scene (see [scene-adaptation.md](scene-adaptation.md)). **150–220 words, one flowing paragraph, English, fully observable and filmable.**

### Template (block order is fixed)

```
Character acting as [NAME]. [Age, build, physique, posture — the body as a
document of their biography]. [The psychological engine in one clause — the
inner drive that explains the physicality]. Vocal profile: [pitch/timbre,
accent/origin, pace and delivery manner, and how the voice breaks or shifts
under emotion]. Key physical habits and tics: [signature tic with its
trigger; stress tic with its trigger; concealment behaviour — what they do
to hide what they feel; the facial mask and the exact condition under which
it cracks]. Eye life: [baseline gaze behaviour, blink quality, catchlights,
how the eyes lead the head]. Walking style: [the gait as characterisation —
named and specific, with weight, rhythm and foot placement]. However, when
[emotional trigger], [the transformation — how posture, gait and face
change]. [Optional: the softening target — the one person or thing that
makes the face genuinely soften].
```

### Rules for each block

1. **Only observable behaviour.** Every inner state gets a body marker. Never "he is nervous"; write the trembling lower lip, the heavy swallow, the long inhale through the mouth and sharp exhale through pursed lips.
2. **Every tic has a trigger.** Not "he cracks his knuckles" but "he cracks his knuckles during mundane conversations to fake confidence". Format: [tic] + [when/why]. Tics without triggers are decoration; tics with triggers are drama.
3. **Name the gait.** A coined name in quotes anchors the biomechanics: a "power-walk", a "peacock strut", a "gallery walk", a "battering-ram stride", a "dreadnought pace". Then unpack it: weight, step, what the torso and arms do, what the head does.
4. **Build in the mask and the crack.** The most cinematic device in a profile is the conditional transformation: the façade and the exact trigger that collapses it. A dominant swagger that crumbles into a childlike slouch when rejected; a booming loudmouth whose face flashes panicked inadequacy when family is mentioned; stern discipline that melts into a radiant smile at one specific person. **Every profile carries at least one "However, when X…" clause.** A character playing two truths at once is the difference between a puppet and a person.
5. **One softening target.** Where it fits, give the face exactly one person, animal or object it genuinely softens for. One, not two. It humanises without diluting.
6. **No wardrobe.** Clothing lives in the wardrobe bible and the prompt's costume line. The profile must survive any costume change.
7. **No camera, no colour.** Acting drives performance, face, voice and motion only.
8. **Physique carries biography.** Age, build and posture tell the backstory: a build "weathered from past struggles", shoulders "perpetually tense", a posture "over-corrected to project authority". Profession, past injuries and self-image must be readable in the body. Take the body-truth from the character brief's "cost on the body"; don't invent a past.

## 2. Eye life — mandatory in every profile and every shot

Dead eyes are the number-one tell of AI-generated acting. Give every character continuous, natural ocular life:

- **Micro-saccades and gaze targeting** on whoever or whatever they attend to. The gaze keeps moving: eyes drift, flick away in thought, scan to a detail and settle back. They never lock frozen on one point.
- **Realistic blink rate and quality**, tied to state: rapid blink bursts under stress; slow calm lids in control; a blink-and-glaze in a moment of dissociation.
- **Live catchlights**: the eyes read as wet, lit and alive.
- **Controlled stillness is chosen, never dead.** If the register is near-unblinking predator calm, keep blinks rare, slow and deliberate — a decision, not a freeze — and let the gaze still shift slowly with intent.
- **Eyes lead the thought.** The eyes reach the target a touch before the head turns; the thought is readable in the eyes before the words come.
- **Eye life reacts to the beat** like every other behaviour: blink rate, gaze steadiness and catchlight warmth shift when the beat shifts.

## 3. The voice prompt — fixed identity, never adapted

Acting is rewritten per scene; **voice is locked**. Each character gets one voice prompt. Whenever the character speaks, it is pasted **verbatim** into the prompt's audio or voice field, and sound-designer uses the same text for the final voices (step 28). If the character appears but says nothing, omit it.

### Formula (1–2 sentences, in quotes)

```
"A [age]-year-old [origin / accent descriptor]. [Timbre and register];
[pace and delivery manner]; [emotional character — and how it shifts under
pressure]."
```

The **vocal profile inside the master profile** describes how speech behaves dramatically (tempo shifts, breaking registers, whispers). The **voice prompt** locks the sound itself. They must agree.

### Chinese rendering

When the production runs Chinese prompts (shotlist-builder), translate the voice prompt **once**, here, and store it next to the English. Never re-translate per shot. Accent descriptors that have no clean Chinese equivalent stay in English inside the Chinese text, followed by a short physical description of the sound.

## 4. File format — `characters/<name>/acting-profile.md`

```markdown
# <NAME> — acting profile

Super-objective (from the character brief): <what they want across the whole story>

## Master profile
<the 150–220 word paragraph>

## Voice prompt — LOCKED, paste verbatim
EN: "<…>"
ZH: "<…>"

## Notes
- Softening target: <…>
- The crack: <trigger → transformation>
- Open: <anything still undecided>
```
