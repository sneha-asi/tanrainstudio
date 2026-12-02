# Failure taxonomy and repair ladder

Every failed check maps to one class below. The class decides the repair, not the check ID alone.

## Failure classes

| Class | Typical check IDs | How it shows | Usual root cause |
|---|---|---|---|
| **Identity** — wrong or drifting face | S1–S3, G3–G5 | Face similarity low (a different person scores ~0.05; the right person in the dark 0.30–0.45) | Weak identity reference; head turns; dark side-on framing; one image generated without the master plate |
| **Wardrobe** — garment, colour or detail wrong | S12, G8 | Garment missing or recoloured | Locked phrase incomplete (e.g. no trousers named); fabric-heavy motion |
| **Story order** — an element appears before its beat, or a payoff is missing | SO2–SO4 | Prop or light visible too early; the planted thing missing at the payoff | Locked text or a prompt names the element early; a "no X" line primes it |
| **Action** — the beat's must-see action is partial or missing | SO5, G12 | "Lights around both" became "around one" | Too many actions in one shot; action stated vaguely |
| **Stray text and artefacts** | S10, S21, G11, G18 | Invented labels or numbers, extra fingers, melting props | Measurements or labels in the prompt ("15 cm"); fast hand action |
| **Prop design** — the object reads as something else | S16, plate VISION checks | A torch that looks like a canister | Prop described by name, not by shape and size |
| **Look and colour** — palette or brightness off target, jumps at cuts | S7, S8, G10, G19, F7 | Lab distance to the beat target or across a cut above threshold | Model's own grade; light described loosely |
| **Camera** — angle or move differs from the prompt | G6, G12 | Top-down became three-quarter; push-in too strong | Camera stated loosely; model default moves |
| **Length and spec** | G1, G2 | Too short, wrong size | Duration or aspect ratio not sent |
| **Provider block** — refused by the provider's filter | — (status `nsfw`) | "Blocked due to potential copyright restrictions" | A composition or reference that resembles known images; not charged |
| **Budget** — no credits, queue full | G0 | `not_enough_credits`, `429 account_queue_full` | Balance below the batch estimate |

## Repair ladder

Cheapest first. Pick the first rung that can fix the class; skip rungs that can't.

| Rung | Repair | Cost | Fixes | Owner |
|---|---|---|---|---|
| 1 | **Trim** the bad seconds (keep the slot length from the cue sheet) | free | Artefact at a clip's start or end; slow AI starts | video-making |
| 2 | **Colour match** to the beat target (LUT) | free | Look and colour within a shot | colourist |
| 3 | **Image edit** of the plate or frame (remove, recolour, fix a hand) | ~$0.04–0.06 | Local plate faults: stray light, stray text, one wrong colour | lira-image-prompts fix lane |
| 4 | **Reference swap**: attach the master plate, add an angle, drop a reference that leaks (e.g. a prop sheet showing the lights lit) | regeneration cost | Identity, prop design, story-order leaks from references | seedance-2-pro-director (video), lira-image-prompts (images) |
| 5 | **Prompt repair**: change only the sections tied to the failure | regeneration cost | Action, camera, wardrobe wording, story-order leaks from the prompt | seedance-2-pro-director repair loop / lira-image-prompts |
| 6 | **Split the shot**: one action per shot | regeneration cost × 2 | The same action failing twice | shotlist-builder, then rung 5 |
| 7 | **Ask the person** | — | Locked text causes the failure; the cap is reached; budget is short | director-eye stages it |

## Class → first rung

| Class | First rung | If it fails again |
|---|---|---|
| Identity | 4 (master plate first, tighter framing) | 6, then 7 |
| Wardrobe | 5 (restore the locked phrase verbatim) | 3 on a frame is not enough for video → 7 if the locked phrase is incomplete |
| Story order | Find the source: locked text → 7; prompt → 5 (describe what IS there, drop the "no X" line); reference → 4 | 6 |
| Action | 5 (one concrete visible action per sentence) | 6 |
| Stray text / artefacts | 1 if at an edge, 3 for plates, else 5 (remove measurements and labels from the prompt) | 6 |
| Prop design | 5 with shape, size and material (not just a name) | 3 |
| Look and colour | 2 | 5 (state the key light) |
| Camera | 5 (angle and move as numbers: "push-in of about ten percent") | lock the camera |
| Length and spec | 5 (send duration and aspect ratio) | — |
| Provider block | 5: change the composition (angle, framing), drop iconic imagery; check references for anything recognisable | 6, then 7 |
| Budget | 7 | — |
