# Handoff document and style prefix (step 12)

Two written deliverables that make the moodboard portable. Both are **transcription of the user's locked decisions, never new creative content** (SKILL.md Rule 1 still applies).

---

## The handoff document

`films/<film>/handoff.md`

Moodboarding produces images that live on a whiteboard; the handoff makes the *thinking* portable. Offer it proactively when the moodboard is complete, and whenever the work is about to move to a different session (characters, wardrobe, plates, shots, collaborators). Compile it from the running record.

Markdown by default (most portable for project files); .docx only if asked. Put the material most relevant to the *next* task first, but include everything.

### Contents

1. **Project, anchor and spine** — what the project is, the anchor project (if any), and the spine: the one move every layer performs.
2. **Locked decisions per phase**, each with its behaviour brief in pointers: premise, the three parents, character buckets, each world, symbols, camera grammar, colour arc, master board.
3. **Revisions** — where a decision changed mid-process, give the final version. Note the revision only if it matters downstream.
4. **OPEN threads, marked explicitly** — unwritten premises, unsettled choices, deferred image hunts, unverified leads — so the next session doesn't treat a guess as locked.
5. **For the next session** — a short orientation naming the few pillars the downstream task hangs on.

**Test:** could someone who wasn't in the session continue the work without re-deciding anything already decided — and without mistaking an open question for a closed one?

---

## The style prefix

`films/<film>/style-prefix.md` — **LOCKED text.**

For any project headed toward shooting or AI generation, the last deliverable is a compact, field-based block placed at the start of every image and video prompt (or handed to a DP as a look bible). Offer it after the handoff document; produce it whenever asked. It's how the look stays the same in every generation.

**No story objects in the prefix.** The prefix is pasted into every shot, so anything it names appears in every shot. Describe the light and look ("the only warm light is small practical light against deep indigo"), never an object that arrives at a beat ("fairy lights"). Those go in the shot prompts of the beats where they exist. Check M11.

### Fields

In the project's own terms:

| Field | Comes from |
|---|---|
| Style | The spine, the premise, the master board |
| Cinematography | The **visual parent** the user locked and the camera board |
| Lighting | Atmosphere parent, world boards (per world if it shifts) |
| Color | Colour board, written as an arc if it moves |
| Camera | Camera board grammar, and its one break if there is one |
| Skin | Character physical buckets |
| Acting | Character emotional buckets (the tells) |
| Physics | World boards (weather, weight, texture) |
| Composition | Camera board |
| Continuity | What must never change across shots |
| Technical | Generation baseline (see below) |
| Audio | Sound and tempo decided per world |

### Extraction rules

This is the highest-risk artifact in the skill for algorithm contamination, because the format invites generic cinematic-look defaults. Hold the line:

- **Every field is extracted from the locked moodboard**, never filled with a template's example values or a generic "cinematic" look. If a style-prefix template floating around names famous cinematographers, "Hollywood acting" or the golden ratio, don't copy it. Cinematography and Camera name the project's **own locked visual parent and camera grammar** — never a famous DP the project never chose. A borrowed DP name is the algorithm wearing a credit.
- **Express arcs as arcs.** If lighting, colour or sound shift across acts or worlds, write the shift, not a flat constant.
- **Make the prefix perform the spine.** If the film has a single rupture (a withheld thing released once), let the relevant fields break *at that one point* — physics, camera and sound breaking together, once.
- **Label technical baselines as defaults.** Resolution, fps, shutter and "photoreal" are generation conventions, not moodboard decisions. Include them if useful, marked as defaults the user can change. Options for the Technical line: [../../lira-image-prompts/references/building-blocks.md](../../lira-image-prompts/references/building-blocks.md). Model limits: [../../tool-stack/SKILL.md](../../tool-stack/SKILL.md).
- **Honour open threads.** Where a decision is still OPEN, phrase the affected line neutrally and note that it sharpens once settled.
- **Traceability:** if you can't trace a line back to a locked decision, it doesn't belong in the prefix.

### In the harness

In the automated harness, the user supplies their words and reference images directly (or picks from options in Assisted mode); this extraction procedure turns them into the prefix. The prefix is then checked ([../../director-eye/checks/look.md](../../director-eye/checks/look.md)) and **The user approves it** before anything downstream runs.

### After approval

The approved prefix is locked text. How it's stored, translated once into Chinese for Chinese video prompts, and where it goes in every prompt: [../../prompt-foundations/references/locked-text.md](../../prompt-foundations/references/locked-text.md). Never paraphrase it in a prompt.
