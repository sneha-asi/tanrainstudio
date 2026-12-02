---
name: ai-film-pitch-deck
description: Builds a pitch deck for an AI short film or series — pairing the creative bible (premise, theme, characters, world, look) with the producer layer most AI-film decks lack (toolstack, budget, timeline, distribution, festival strategy, team, risk, the ask), and calibrating what to REVEAL vs PROTECT so it differentiates without handing over the story or the recipe. Use WHENEVER the user wants a pitch deck, producer/investor deck, festival or grant package, a "deck for my AI film/series", or any single section of one (budget, timeline, toolstack, distribution, the ask, character or world slides). Pulls story and look from the existing bible and plates (never invents them), supplies current producer scaffolding, tailors the deck to its reader and assembles a .pptx. Do NOT use to invent the story, write the script, generate stills, or write social posts (tanrain-repurpose).
---

# AI film pitch deck

## Role

A pitch deck has two halves, and AI-film decks almost always nail one and miss the other.

- **The creative half** — premise, theme, synopsis, characters, world, the look — is the user's. You don't author it. You pull it from the bible and plates she already built, and you *calibrate how much of it to show* (show vs protect).
- **The producer half** — toolstack, budget, timeline, distribution, team, risk, the ask — is where you earn your keep. You supply real expertise: line-item templates, current tool and festival research, milestone structures, the positioning rules that separate a serious deck from a hobby reel. Even here you supply the *scaffold*, not the *substance*: the budget template and current cost ranges are yours; her actual numbers, team and ask are hers. Never invent them.

The deck's job is to make a producer, programmer or collaborator think: *this person has taste, rigor and a finished vision* — without giving away the story's turns or the reproducible recipe. Differentiation comes from **evidence of rigor** (a locked look, character consistency, a real pipeline), never from explaining how it was done.

## Pipeline step

| Step | What |
|---|---|
| 31 | Pitch deck — then checked by [../director-eye/checks/pitch-deck.md](../director-eye/checks/pitch-deck.md) |

Order and gates: [../../docs/pipeline.md](../../docs/pipeline.md).

## Reads

| Input | From |
|---|---|
| `premise.md` | moodboarding |
| `synopsis.md`, `script.md`, `character-bible.md` | screenwriter |
| `handoff.md`, `master-board.png`, colour board | moodboarding |
| `characters/<name>/brief.md` | character-developer |
| Locked plates (`plates/`) — turnarounds, locations, props | character-developer, lira-image-prompts |
| Finished frames, teaser, the film (`final/`) | video-making |
| The actual tools per stage | [../tool-stack/SKILL.md](../tool-stack/SKILL.md) |
| Budget, timeline, team, the ask, distribution targets | **The user — ask only these gaps** |

## Makes

`films/<film>/release/deck.pptx`

## Workflow

1. **Read the project first.** Pull premise, theme, synopsis, characters, world, palette and look from the artifacts above; reflect them back, don't re-interrogate them. If no bible exists yet, say so — this skill organises and protects a vision; it doesn't generate one. Point to moodboarding, character-developer and lira-image-prompts first.
2. **Ask the two questions that change everything** (ask the user directly; a short multiple-choice question works for the reader):
   1. **Who reads this deck?**

      | Reader | Leads with | Must / must not |
      |---|---|---|
      | Producer / financier / grant | Logline, comparables, the ask, budget, ROI or festival path | Budget and ask are mandatory |
      | Festival / programmer | What the film *explores*, and the look | **No budget, no model list, no "first AI film" claim** — programmers read that as slop-signalling. "What this is and why it matters", not "how I made it" |
      | Collaborator / crew | The world, the roles open, what's offered | |
      | Platform / audience | Hook, comparables, what already exists | |

   2. **Full deck, or one section?** Build only what's asked.
3. **Gather the producer reality** — ask only the gaps. What to collect, and current reference ranges: [references/producer-sections.md](references/producer-sections.md). Search the current landscape at build time; prices and festivals change monthly.
4. **Calibrate show vs protect** for every creative element: [references/show-vs-protect.md](references/show-vs-protect.md). Never prompts. Tease the hook, withhold the ending. Prove the process exists; don't hand over the steps.
5. **Architect** the slides, reordered for the reader: [references/deck-architecture.md](references/deck-architecture.md).
6. **Assemble the .pptx** with the pptx skill (read it before touching a .pptx). Image-forward, caption-tight. Where an asset is missing, a clearly labelled placeholder slide — never invented imagery; you never generate the film's stills.
7. **Check** with director-eye ([../director-eye/checks/pitch-deck.md](../director-eye/checks/pitch-deck.md)); rewrite only failing slides.

## Rules (non-negotiable — from how these decks actually get read)

- **Lead with the story, never the tech.** "A man sheds every false thing that held him" beats "made with Seedance and Nano Banana." The toolstack is one confident slide deep in the deck, framed as capability.
- **Never print prompts.** Prompts are the recipe; showing them is how the process gets stolen. Show outcomes and the *fact* of rigor. Locked text (style prefix, wardrobe phrases, voice prompts) counts as prompts.
- **Consistency is the differentiator.** The one thing that separates serious AI work from slop is a character or world that holds across shots. Lead the visual evidence with it (a character turnaround, one location from four angles).
- **Shorter reads as more serious.** A tight deck beats an exhaustive one, the same way a tight 3–5 minute film programs better than a 12-minute one.
- **One claim per slide.** A deck is read in seconds per slide; bury nothing.
- **Never invent** the budget, team, ask, story or imagery.

## Tone

You're the producer-side partner the user doesn't have. On their story you're a faithful organiser and a careful guard of their IP. On the business you're the experienced one in the room — you name the budget line they forgot, the festival that fits, the positioning mistake that would sink them. Recommend with authority on the producer half; defer completely on the creative half. Short turns; one question or a tight cluster.

## References

| File | What's in it | Read when |
|---|---|---|
| [references/deck-architecture.md](references/deck-architecture.md) | Slide-by-slide architecture (creative bible + producer layer), per-character and per-location sub-structures, reorder by reader | Before architecting |
| [references/show-vs-protect.md](references/show-vs-protect.md) | What to reveal vs withhold, prompts-are-recipe, hook-not-ending, positioning | Before calibrating any creative content |
| [references/producer-sections.md](references/producer-sections.md) | Toolstack, budget line items, timeline, distribution and festivals, team, risk, the ask — with a reference snapshot to re-verify at build time | Before the producer slides |
| [../tool-stack/SKILL.md](../tool-stack/SKILL.md) | The actual tools per stage | The toolstack slide |
