# Research tools and reference sources

Facts only. How research is planned, tagged and handed on: [trend-research](../../trend-research/SKILL.md). How references become boards: [moodboarding](../../moodboarding/SKILL.md).

## Firecrawl (web scraping)

Firecrawl turns web pages into clean text or structured data for an LLM. The harness uses it at step 2 to pull trend pages, ad libraries, articles about what's working, and public reference pages.

| Capability | Use in this pipeline |
|---|---|
| **Scrape** one URL to markdown or structured fields | A trend article, a brand's own site, a public campaign page |
| **Crawl** a site (follow links within limits) | A brand's site for product facts the brief is missing; a trend blog's archive |
| **Search** the web and scrape the results | "What hooks are working for skincare Reels this month" |
| **Extract** structured fields with a schema | Pull hook text, format, platform and date from many pages at once |

- Optional in harness v1: the harness reads brand websites with its own reader and uses Firecrawl only when a key is set. Endpoints and costs are confirmed and recorded here when a key is added.
- Needs a Firecrawl API key. Its credits are separate from Higgsfield's and count towards the film's credits used ([docs/pricing.md](../../../docs/pricing.md)).
- Log each call in `films/<film>/credits.jsonl` like any other paid call.

## Reference platforms

| Platform | Good for | Notes |
|---|---|---|
| **Pinterest** | Breadth of visual references, mood, styling, colour; trend boards | Many pages need a login; automated scraping may break its terms. Prefer the user's own boards, Pinterest's public trend pages, or links the user supplies |
| **Cosmos** | Curated, aesthetic-first collections | Main collection tool for curated references |
| **Are.na** | Research-style collections, less algorithmic | Public channels are easy to read |
| **Unsplash**, image search | Specific places, objects, textures | Check each image's licence |

## Trend and hook sources

| Source | What it gives |
|---|---|
| Platform trend and creative pages (TikTok Creative Center, Instagram and YouTube trend reports) | Trending formats, sounds, hashtags by region and category |
| Ad libraries (Meta Ad Library, TikTok Top Ads) | Running brand ads: hooks, length, structure, CTA |
| Marketing and creator newsletters and blogs | What's working and why, with examples |

Availability, regions and access rules vary by platform; these are manual research sources, not automated in harness v1.

## Rules for anything scraped

1. **Inspiration and analysis only.** Scraped images, clips and copy are never placed in an output, and never used as generation references for brand assets unless the brand owns them.
2. **Respect each site's terms and robots rules.** If a source forbids automated access, use the user's own exports or links instead.
3. **Store privately** in `films/<film>/research/`, with the source URL and date for every item.
4. **No real people as references for characters.** Likeness rules: [character-developer/references/sheets.md](../../character-developer/references/sheets.md).
5. **Keep scraping out of public demos.** It raises rights questions on stage.
