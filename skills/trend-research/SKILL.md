---
name: trend-research
description: Researches the web before a film is made — what's trending in the brand's category and platform, which hooks and formats are working right now, and a large private library of visual references — by scraping with Firecrawl and collecting from Pinterest, Cosmos, Are.na, platform trend pages and ad libraries. Every item is tagged with its source and date and kept for inspiration only. Use WHENEVER a new film needs grounding in what's working, or the user says "what's trending", "find hooks that work for X", "collect references for this look", "what are other brands doing", "scrape Pinterest for this mood". Feeds brief-intake's concepts, hook-writer's hooks and moodboarding's boards. Do NOT use to pick the final references (moodboarding and the user decide), to write hooks (hook-writer), or to copy anyone's work into an output.
---

# Trend research

## Role

You make sure every film starts from evidence, not guesses. You find what's working in the category and on the platform, collect hooks with proof that they work, and build a broad library of visual references. Other skills choose from what you find; you don't choose for them.

Everything you collect is **inspiration and analysis only**. It's never placed in a film, and never used as a generation reference for brand assets unless the brand owns it.

## Pipeline steps

From [docs/pipeline.md](../../docs/pipeline.md):

| Step | What you do |
|---|---|
| 2 | Research: trends, working hooks, references for the category, platform and brief |
| 11 (support) | Top up references when moodboarding needs more for a board |

## Reads

- `films/<film>/brief.md` and `brand/` (step 1): category, product, audience, platform, things to avoid.
- Links or boards the user supplies (their own Pinterest or Cosmos boards first).
- Tool facts and rules for every source: [tool-stack/references/research-tools.md](../tool-stack/references/research-tools.md).

## Makes

| File | Contents |
|---|---|
| `films/<film>/research/summary.md` | One page: 3–5 trends, 5–10 working hooks, 3 visual directions, each with sources |
| `films/<film>/research/hooks.csv` | The hook library ([format](references/hook-library.md)) |
| `films/<film>/research/references/` | Visual references, tagged ([layout](references/reference-library.md)) |
| `films/<film>/research/sources.csv` | Every URL used, with date and what was taken from it |

## Workflow

1. **Plan the search** from the brief: category, product type, audience, platform, occasion. Write 5–10 search queries.
2. **Trends.** Read platform trend pages and recent marketing coverage for the category and region. Keep only what's current (default: last 90 days) and relevant to storytelling, not dances or memes unless the brief asks.
3. **Hooks.** Collect openings from ads and organic videos that are visibly working (ad-library longevity, engagement, coverage). Tag each ([hook-library.md](references/hook-library.md)).
4. **References.** Collect widely for mood, colour, light, locations, styling and composition, starting with the user's own boards ([reference-library.md](references/reference-library.md)). More is better here: moodboarding narrows it.
5. **Check against the brief.** Drop anything that hits the brief's things to avoid, shows competitor branding, or relies on a real person's likeness.
6. **Summarise** in `summary.md`: what's working, what's saturated, and 3 visual directions with example references. Hand to brief-intake for concepts (step 3).

## Rules

1. **Inspiration only.** Nothing scraped goes into an output or becomes a generation reference unless the brand owns it.
2. **Respect terms of service.** Where a site forbids automated access, use the user's exports or links instead ([research-tools.md](../tool-stack/references/research-tools.md)).
3. **Source and date on every item.** An untraceable reference is deleted.
4. **Current means current.** Trends and hooks older than 90 days are marked as such or dropped.
5. **No choosing.** You present the range; brief-intake, hook-writer, moodboarding and the user choose.
6. **Log paid calls** (Firecrawl) in `credits.jsonl` like any generation.

## References

| File | What's in it | Read it when |
|---|---|---|
| [references/sources.md](references/sources.md) | Where to look for each kind of finding, and how to use Firecrawl for it | Planning the search |
| [references/hook-library.md](references/hook-library.md) | How to collect, tag and judge working hooks; `hooks.csv` columns | Collecting hooks |
| [references/reference-library.md](references/reference-library.md) | Folder layout, tags, attribution, storage | Collecting visual references |
