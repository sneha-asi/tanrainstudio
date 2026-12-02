# Producer sections

The scaffolding most AI-film decks lack. You supply the framework and current reference; the user supplies their real numbers, team, and ask. Never invent their budget or their ask — give them the template and the ranges to fill in.

> **Search current at build time.** Tool names, prices, models, and festival dates change *monthly*. The snapshot below is mid-2026; treat it as a starting reference and **web-search the current landscape** when building, then reflect today's options. Don't hardcode a price into a deck without checking it still holds.

## 1 — Production pipeline / toolstack

Frame as **capability and stages**, not a model brag (see [show-vs-protect.md](show-vs-protect.md)). One slide: the pipeline stages, the tool(s) at each, one line on why.

**The actual stack** — use this for the slide; never list tools she doesn't use: [../../tool-stack/SKILL.md](../../tool-stack/SKILL.md). Show it at category level (story → look → plates → shots → sound → finish), never as a step-by-step workflow.

**Market landscape (comparables only)** — what else is out there, mid-2026 snapshot, verify current. Useful for positioning and the risk slide ("pipeline is tool-agnostic by stage"), not for the toolstack slide itself:

- **Script / story:** Claude, ChatGPT.
- **Concept art / stills / character refs:** Midjourney, Flux, Seedream 4.5, Nano Banana (Pro), Leonardo, Higgsfield (Soul for identity-locked characters).
- **Video generation:** Seedance 2.0, Kling v3, Veo 3.1, Runway Gen-4, Hailuo, WAN, LTX, Higgsfield.
- **Voice / dialogue / SFX:** ElevenLabs, Fish Audio.
- **Music / score:** Suno, Udio, ElevenLabs Music.
- **Upscale / restore:** Topaz (Video AI, Gigapixel).
- **Edit / finish:** DaVinci Resolve, Premiere Pro.
- **All-in-one platforms:** ImagineArt, Melies, MindStudio Workbench, Higgsfield.

The slide shows the *spine* of the pipeline, not the prompts that ride it.

## 2 — Budget

A line-item table the user fills with real numbers. The compute cost is only part of a producer budget — name the rest. Mid-2026 reference: a **3-minute AI short runs roughly $60–175 in pure compute**, with **video generation 60–70% of that**, and **re-generation loops the single biggest drain** (cap per-shot regen attempts). Scale by length, shot count, and quality tier. Verify ranges at build time.

Line items:
- **Compute / subscriptions** — image, video, voice, music generation credits. (The bulk; video dominates.)
- **Re-generation contingency** — the overrun reality; budget 15–25% on top, the biggest real-world cost.
- **Music & sound licensing** — if any non-AI or commercially-licensed assets are used.
- **Voice talent** — if human VO is layered over or instead of AI voice.
- **Human roles / time** — director, editor, sound designer, colorist, compositor/cleanup. Even solo, assign a value to the hats worn, or list actual collaborators' fees.
- **Festival submission fees** — ~$5–60 per festival × number of submissions (see distribution).
- **Upscale / mastering / delivery** — finishing and format deliverables.
- **Legal / rights review** — clearing assets, likeness/voice permissions (festivals require this).
- **Marketing** — poster, trailer cut, key-art (optional but real for a producer deck).
- **Contingency** — overall buffer beyond regen.

Distinguish **per-film compute** (cheap) from **total production cost** (compute + labor + licensing + festival + finishing). A producer wants the total, honestly stated.

## 3 — Timeline / schedule

Phases with realistic ranges. **Compute-fast is not craft-fast** — a clip generates in minutes, but a polished, *consistent* narrative short is realistically weeks, and a multi-episode series is months. State both so the reader trusts the number.

- **Development** — script, visual bible, look-lock.
- **Asset build** — character reference sheets, location/prop plates, palettes.
- **Production** — shot generation + per-shot iteration (the long pole; regen loops live here).
- **Post** — assembly, sound design, voice, music, color, upscale.
- **Delivery & festival window** — mastering, deliverables, submission cycle.

Give milestone dates, not just durations, for a producer deck.

## 4 — Distribution & festival strategy

Where it goes and how it's positioned. **Search current festivals/deadlines at build time** — the circuit shifts fast. Mid-2026 landscape (verify): a dedicated AI-film festival circuit exists, mostly submitted via **FilmFreeway** — e.g. LifeArt (IMDb-qualifying, Hollywood + Mumbai/New Delhi presence), the monthly AI International Video Festival (Munich), AIFFI, AI Movie Awards (Mallorca), Red Rocks AIFF, large-prize competitions (e.g. Project Odyssey), Artefact × mk2 (France), AI for Good (UN/ITU). Note for India-based makers: India leads global AI-video submissions and several festivals have Indian screening partners.

Strategy slide covers:
- **Festival targets** — the few that fit *this* film's tone (curatorial fit beats prestige; research what each has programmed).
- **Positioning** — lead with what the film explores, not the model list or a "first AI" claim. Shorter (3–5 min) programs more easily.
- **Submission discipline** — track submissions; ~15 strategic submissions per film is a common ceiling before moving on.
- **Platform plan** — YouTube/Vimeo + curated contexts. AI films reach smaller but more engaged audiences; a curated rollout can outperform one viral spike.
- **Rights compliance** — own or clear every asset, disclose tools used, secure likeness/voice permissions. Festivals require it; producers check it.

## 5 — Team

Key creatives and roles. Solo makers list the hats (director / editor / sound / look-dev) so the work reads as a production, not a hobby. Real collaborators get name + role + one credit line.

## 6 — Risk & mitigation

Name the risks before the reader does; pair each with how the process already answers it.
- **IP / rights** → assets cleared, tools disclosed, permissions secured.
- **Model / tool risk** (a tool changes or vanishes) → pipeline is tool-agnostic by stage; assets and bible are portable.
- **Consistency risk** (the classic AI failure) → locked visual bible + per-character reference sheets + anchor discipline; show the consistency evidence.
- **Quality / flicker / morph** → upscale + finishing pass; human edit and color in post.

## 7 — The ask

Tailored to the reader (see [../SKILL.md](../SKILL.md#workflow)). The user's real ask — never invented:
- **Producer / financier / grant:** the amount, use of funds, what they get (credit / equity / ROI or festival path), and the timeline to deliver.
- **Collaborator:** roles needed, what's offered (credit, share, experience).
- **Festival:** no money ask — selection is the ask; lead with fit.
- **Platform:** audience, comparables, what exists, why it performs.

State one clear ask. A deck that asks for everything asks for nothing.
