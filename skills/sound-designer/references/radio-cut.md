# Radio cut and cue sheet (steps 8 and 9)

The whole film as audio only. Cheapest version of the film; pacing is fixed here. When it's locked, its cue sheet sets the length of every shot.

## Step 8 — Temp bed

Placeholder music, SFX and ambience so the audio feels like a film.

| Layer | What it does | Source |
|---|---|---|
| Ambience (room tone, world bed) | Tells the ear where we are; carries the world's tempo from the moodboard | Recorded, or royalty-free libraries |
| SFX (spot effects) | Hard sync events: door, footstep, glass, breath | Libraries, or recorded |
| Music | Only where the user wants it; temp is for timing and feel | YouTube Audio Library or other royalty-free sources |

Sources and their terms: [../../tool-stack/references/audio-and-sources.md](../../tool-stack/references/audio-and-sources.md).

Rules:
- **Per world, per moodboard.** Each world's ambience and tempo come from the sound decisions in `handoff.md`. Don't impose a genre bed.
- **Under-score at the charged moments** is Tan's recurring instinct (cut the sting, keep the hum) — [../../director-eye/references/taste-notes.md](../../director-eye/references/taste-notes.md). Advisory, hers to apply.
- **Log every asset** in `audio/temp/log.md`: file, source URL, licence, allowed use (private timing only / release OK).

## Step 9 — Assemble

Order of work:
1. **Dialogue first.** Lay every scratch line (`audio/scratch/<beat_id>_<character>.wav`) in script order with the pauses the script implies (beats, assessments, silences).
2. **Action time.** Leave room for action beats using the estimates in `line-timing.md`. A silent stretch of picture still takes time — fill it with ambience, not nothing.
3. **Ambience and SFX** under each scene.
4. **Music** last, if any.
5. **Scene by scene, then the whole film.** If an end card is requested, reserve its seconds (from `brief.md` / `hook.md`) after the last beat; the total must not exceed the target length in `brief.md` (current maximum for brand films: 60 s). Export `radio-cut.wav` (48 kHz, 24-bit WAV).

Then write the cue sheet from the assembled timeline (below), and send it to director-eye: [../../director-eye/checks/radio-cut.md](../../director-eye/checks/radio-cut.md). Fail → back to screenwriter (step 5). Pass → the user approves the script by listening (APPROVAL B) → **lock `radio-cut.wav` and `cue-sheet.csv`.**

---

## `cue-sheet.csv` — the timing contract

One row per beat. A beat is anything that will become all or part of a shot: a spoken line, an action beat, a reaction, a pause that holds, an establishing moment. Times are seconds from the start of the film, three decimals.

| Column | Type | Meaning |
|---|---|---|
| `beat_id` | text | The Beat ID from screenwriter's `line-timing.md`, exactly: `<scene>-<beat>` (e.g. `12-3`). Every row — dialogue, action, reaction, pause — uses this one format, so shotlist-builder and video-making can join on it |
| `scene` | int | Scene number from the locked script |
| `start_s` | float | Start time in the radio cut |
| `end_s` | float | End time in the radio cut |
| `type` | enum | `dialogue`, `action`, `reaction`, `pause`, `establishing`, `transition` |
| `character` | text | Speaker or focal character; empty if none |
| `text` | text | The line, or a short description of the action |
| `audio_file` | text | Path of the scratch (later final) audio for this beat, if any |
| `notes` | text | Anything shots must respect (e.g. "line overlaps next beat by 0.4 s") |

Example:

```csv
beat_id,scene,start_s,end_s,type,character,text,audio_file,notes
3-1,3,41.200,44.000,establishing,,Courtyard at dawn,audio/temp/3-1_ambience.wav,
3-2,3,44.000,46.350,dialogue,mira,"Where were you?",audio/scratch/3-2_mira.wav,
3-3,3,46.350,48.900,pause,arjun,Arjun doesn't answer,,hold on Arjun
3-4,3,48.900,52.100,action,mira,She drops the keys on the table,audio/temp/3-4_keys.wav,
```

Rules:
- `beat_id` values come from `line-timing.md`; don't invent new ones here. If the radio cut needs a beat the timing sheet doesn't have (a held pause, say), ask screenwriter to add it so the IDs stay one list.
- Rows are in time order, no gaps and no overlaps unless `notes` says so. Code can check this ([../../director-eye/checks/radio-cut.md](../../director-eye/checks/radio-cut.md)).
- Every dialogue line in the script has exactly one row.
- After the lock, IDs never change. Shots reference beats by `beat_id`.

## Who reads the cue sheet

| Reader | Uses it to |
|---|---|
| shotlist-builder | Size every shot and group beats into prompts |
| video-making | Conform each generated clip to its slot |
| director-eye | Check shot lengths and the final cut's timing |
| sound-designer (step 28) | Fit each final line to its slot |
