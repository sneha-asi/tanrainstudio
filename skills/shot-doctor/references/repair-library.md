# Repair library

Repairs that worked, and patterns that didn't, from real runs. Newest first. Add an entry whenever a repair succeeds or the same failure happens twice.

Format: **class · model** — what failed → root cause → repair → result.

## Stargazing test film (2 Dec 2026)

- **Provider block · Seedance 2.0** — shot 05-01 (two women lying on a blanket seen from straight above, a shooting star crossing) returned `nsfw`: "blocked due to potential copyright restrictions"; not charged → likely the composition resembles well-known images → repair drafted with the locked prompt assembler: low side-on camera at blanket height, with hands in the near foreground. Local character and hilltop plates were reviewed for visible wordmarks. Live estimate, retry and shot checks pending.
- **Check tool · face_check** — a character mostly hidden behind another was scored against the other's face (false fail, 0.14) → assign every face to its best-matching character, skip faces under 48 px, and give no verdict with fewer than 2 judgeable faces.

- **Story order · Soul Cinema / Seedance 2.0** — fairy lights appeared in storyboard frames and empty location plates before beat 03-01 → the locked style prefix said "the only warm light is amber fairy lights" → a "no fairy lights" line in the prompt did *not* fix plates (retry 2 still had lights); a Kling 4.0 edit "remove every small glowing light" on the retry did (rung 3). **Lesson:** style prefixes must not name beat-bound elements; `story_order_lint.py` now flags this before spend, and the person decides the prefix change.
- **Identity · Soul 2.0** — two portraits from the same locked phrase gave two different women (similarity 0.05) → text alone doesn't hold a face → keep one master, make every other view as an **edit of the master** (Kling 4.0 edit), which held the face (0.59).
- **Stray text · Soul Cinema** — prop plate printed "15 cm" on the torch → the prompt gave its length in cm → Kling edit "remove all printed text" fixed it (rung 3). **Lesson:** never put measurements or numbers in image prompts; describe size by comparison ("hand-sized").
- **Prop design · Soul Cinema** — "a small matte-black metal hand torch" rendered as a canister → name alone is ambiguous → describing the shape ("cylindrical… round glass lens at one end… rubber button on the side") fixed it (rung 5).
- **Wardrobe · Soul 2.0** — NOOR rendered with bare legs → her locked phrase named no trousers → the person added "dark-grey hiking trousers" (rung 7). The shot then rendered khaki-olive trousers: colour words drift at night; WARN only.
- **Action · Seedance 2.0** — "loops the lit string around both their shoulders" → drape around one woman only → two actions in one sentence. Next time: one sentence, one action, with the end state stated ("both women are wrapped in the same string of lights").
- **Budget · Higgsfield** — two of five shots refused with "credit balance too low" (not charged) → no balance check before the batch → `G0` added: check the balance against the batch estimate first.
- **Colour · Seedance 2.0** — shot 02-01 came out greyer than its approved storyboard frame (ΔE 7.8) → model's own grade → a colourist LUT at strength 0.6 brought it to ΔE 3.2 (rung 2, free).
