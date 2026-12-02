# Voice production (steps 7 and 28)

Scratch voices make the radio cut the right length. Final voices replace them once picture exists. Tool facts and limits for ElevenLabs: [../../tool-stack/references/audio-and-sources.md](../../tool-stack/references/audio-and-sources.md).

## Beat IDs and file names

Every spoken line is a beat with a Beat ID from screenwriter's `line-timing.md`: `<scene>-<beat>` (e.g. `12-3`). The same ID is used in `cue-sheet.csv` and the shotlist. Audio files add the speaker:

```
<beat_id>_<character>.wav     e.g.  12-3_mira.wav
```

Never renumber after the script lock. If a line is added later, screenwriter assigns its Beat ID.

---

## Step 7 — Scratch voiceover

**Goal: the right length, not a good performance.**

| Input | From |
|---|---|
| Line text, speaker, parentheticals | `script.md` (locked) |
| Estimated seconds per line | `line-timing.md` (screenwriter) |
| Voice prompt, if one exists yet | `characters/<name>/acting-profile.md` (acting-director, step 16 — often not done yet at step 7) |

Procedure:
1. Pick one placeholder voice per character, roughly the right age and register. If the acting profile already exists, use its voice prompt; if not, a stock voice is fine — it's scratch.
2. Generate each line as its own file: `audio/scratch/<beat_id>_<character>.wav`.
3. Compare each file's length to its `line-timing.md` estimate. Flag any line more than ±30% off: either the estimate or the delivery is wrong. Pass the list back to screenwriter if the estimate was wrong; regenerate with a different pace if the delivery was.
4. Note parentheticals (whispered, interrupted) in the generation direction so the scratch is roughly the right *kind* of length — a whisper and a shout run differently.

**Or record it.** The user or anyone reading the lines into a phone is a valid scratch. Same naming, same timing check.

---

## Step 28 — Final voices

Runs after picture is locked (shots generated and assembled to the cue sheet).

| Input | From |
|---|---|
| Voice prompt per character — **LOCKED text** | `characters/<name>/acting-profile.md` (acting-director) |
| Line text and direction | `script.md` |
| Each line's slot (start, end) | `cue-sheet.csv` |
| Locked picture | `final/` from video-making |

Procedure:
1. **Build each character's voice from the locked voice prompt, word for word.** Don't adapt the voice prompt per scene — acting-director's rule: acting is rewritten per scene, voice is locked. Scene-specific delivery (quieter, breaking, rushed) goes into the line's direction or generation settings, never into the voice prompt.
2. Generate every line: `audio/final/voices/<beat_id>_<character>.wav`. Keep 2–3 takes for lines with a strong emotional turn; the user picks.
3. **Fit to the cue.** Each final line must fit inside its cue-sheet slot. Over by a little: regenerate faster or tighten pauses. Over by a lot: flag it — the picture was cut to the cue, so the line has to give, or the user re-cuts.
4. **Sync check.** Where the character's mouth is visible in picture, check the line lands on the moving mouth. Lip sync itself is a known gap ([../../../CLAUDE.md](../../../CLAUDE.md)); flag shots where the mismatch is visible.
5. Breath and physics match the picture: a character who just ran can't speak in a steady voice (acting-director, body rules).

## Done when

- Every line in the script has a final file named by Beat ID.
- Every file fits its cue slot.
- Every character's voice was built from its locked prompt, unchanged.
- Takes and choices are logged in `audio/final/voices/log.md`.
