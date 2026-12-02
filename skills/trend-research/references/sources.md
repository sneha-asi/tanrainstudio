# Sources

What to look for, and where. Tool facts, access rules and terms-of-service cautions are in [tool-stack/references/research-tools.md](../../tool-stack/references/research-tools.md); don't repeat them here.

## By finding

| Finding | Where to look | How |
|---|---|---|
| **Trending formats and sounds** | Platform trend and creative pages for the category and region | Firecrawl scrape of the public page; note the date range shown |
| **Brand ads that are working** | Ad libraries (search the category and 3–5 competitors) | Long-running ads are a signal they perform; record start date and variants |
| **Why things work** | Marketing and creator newsletters, case studies, campaign write-ups | Firecrawl search for "<category> storytelling ad", "<platform> hook examples <year>" |
| **Visual references** | The user's own Pinterest or Cosmos boards first, then public Pinterest pins and boards, Are.na channels, Unsplash | User exports or links; Firecrawl only where the site's terms allow |
| **Brand facts missing from the brief** | The brand's own website and press pages | Firecrawl crawl limited to the brand's domain; facts go to brief-intake with the URL |

## Using Firecrawl

| Need | Capability |
|---|---|
| One page as clean text | Scrape |
| A whole small site (the brand's) | Crawl, limited to its domain and a page cap |
| Find pages first | Search, then scrape the top results |
| The same fields from many pages (hook text, platform, date) | Extract with a schema matching [`hooks.csv`](hook-library.md) |

Firecrawl is optional in harness v1 (see [research-tools.md](../../tool-stack/references/research-tools.md)).

## Search query patterns

- `<category> <platform> ad hook <month year>`
- `best performing <category> video ads <year>`
- `<occasion> brand storytelling campaign <region>`
- `<mood word> <subject> aesthetic` (for references)
- `<competitor> campaign` (for analysis only; never copied)

## What to ignore

- Anything older than 90 days, for trends and hooks (references can be older).
- Viral content that depends on a real person's face, voice or fame.
- Content in the brief's things to avoid.
