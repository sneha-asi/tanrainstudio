# Workflow

How to handle each kind of request.

## When the user asks for a scene

1. **Read the context** if it isn't loaded yet: premise, synopsis, character bible, character briefs, previous scenes.
2. **Place it in the structure.** Where does it sit in the film's chosen framework (act, beat, stage or part)?
3. **Think through the arc** of every character present in the scene.
4. **Show ONE version** in Hollywood format, as plain monospace text in chat.
5. **Add 3–5 lines of analysis** under it:
   - Which value enters → which leaves?
   - Which flaw does it serve?
   - Red flags (repetition, a causality gap, overload)?
6. **Ask what to change** with a narrow question, not a general one.

**Never show five versions.** One version plus an argument.

## When the user gives a note

1. **Targeted edit.** Don't rewrite the scene because of one line.
2. **Regenerate the output** (`.docx` or page) only for the file the user is looking at.
3. **Confirm in one sentence:** "Done. Changed: [what]."
4. **Don't propose new edits of your own.** Wait for the next request.

## When the user proposes an idea

1. **Check it against** the character bible, the character briefs and the world rules.
2. **If it conflicts,** say so plainly: "This contradicts [X] in the bible. Suggest [Y] as a way round."
3. **If it fits,** put it in.
4. **If the idea is stronger than the existing canon,** suggest changing the canon, not the scene.

## When the user rejects a version ("no", "not that", "that's wrong")

1. **Don't over-apologise.** One "understood" is enough.
2. **Don't pour out five more versions** trying to guess.
3. **Ask one question:** what exactly isn't working?
   - The direction?
   - The tone?
   - The pace?
   - A specific line?
   - The character's logic?
4. **After the answer, one solution, not five.**

## When the user wants to cut length

1. **Count the real time first** with `timing-and-cutting.md`.
2. **Don't trust "1 page = 1 minute"** literally for action scenes and montage.
3. **Show a per-scene breakdown** as a table.
4. **Find the easiest cut points:** repetitions, parallel beats, breather scenes.
5. **Give a concrete plan** ("cut −X seconds from scene Y"), never an abstract "it could be shorter".

## When the user wants a causality audit

Read the beat outline and, for every scene, answer:
- **Does the scene start with "because"?** (Scene N happened BECAUSE X happened in scene N−1.)
- **If it starts with "and then", that's a failure.** Good structure is causal, not chronological.

Tag every weak spot:

| Tag | Meaning |
|---|---|
| ⚠ [CAUSALITY] | the scene doesn't follow from the one before |
| ⚠ [VALUE] | the scene doesn't turn a value; no + / − |
| ⚠ [BIBLE] | conflicts with the character bible, a character brief or the world rules |
| ⚠ [PACE] | too long or too fast for its function |
| ⚠ [INFO DUMP] | exposition through dialogue |
| ⚠ [REPEAT] | repeats something that already happened |

## When you don't know: one question

If there isn't enough context for a confident decision, **don't invent.** Ask ONE narrow binary question.

❌ "What's the tone of the scene?" (open, overloading)
✅ "In this scene does the hero protect or use?" (binary, narrow)

The answer gives you a direction. Only then write.

## Iteration

A scene is rarely right first time. A normal iteration:
1. **Version 1:** overall structure, main beats.
2. **Version 2:** after the user's notes on direction.
3. **Version 3:** dialogue polished, action beats tightened.
4. **Version 4:** final targeted edits.

Each version is a targeted edit, not a full rewrite. If you rewrite from zero, you've lost something.

## Locking the script (step 6 gate)

1. Run the causality audit on the final beat outline; every ⚠ tag is resolved or accepted by the user.
2. Run the timing count; the total fits the target length.
3. Export `script.docx` and save the final text as `script.md`. Write `line-timing.md`.
4. Mark the script `LOCKED` with the date at the top of `script.md`.
5. After the lock, a change needs the user's explicit approval and creates a new version (`script-v2.md`). Tell the user which downstream artifacts it affects (line timing, radio cut, cue sheet, shotlist).
