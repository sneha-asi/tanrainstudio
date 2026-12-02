# Brand experience

What a brand sees and does in the harness. The pipeline underneath has 32 steps ([pipeline.md](pipeline.md)); the brand sees **one form, four approvals and the finished film**.

## Principles

1. **Input → output.** The brand types one line, adds its brand kit or website, and gets a film. Everything between is automated and checked.
2. **Two things are required; everything else is optional.** Every option has a sensible default, and the harness says which defaults it used.
3. **Every extra is a switch.** Hook, captions, disclaimer, end card, music, voice, extra formats: on or off, nothing assumed beyond the defaults below.
4. **The brand only stops four times**: story, moodboard, storyboard, cost. Nothing is generated at cost before the fourth.
5. **Plain words, no craft jargon.** The brand never sees prompts, model names, plates or check IDs (and never sees Tan's method).
6. **The cost is always visible**, and every change shows its new cost before it runs.
7. **The AI never decides for the brand.** It drafts options; the brand picks. Every choice is logged as the brand's.

## The flow

```
FORM (1 minute) ─▶ automated ─▶ ① STORY ─▶ automated ─▶ ② MOODBOARD ─▶ ③ STORYBOARD ─▶ ④ COST ─▶ automated, checked ─▶ FILM
                                 approve                 approve        approve        approve                       download
```

| Brand stop | Pipeline | What happens before it, automatically |
|---|---|---|
| ① Story | Approval A (concept) + B (script) | Brief built from the form, brand read from the kit or website, research, 2–3 concepts; after the pick: script, timing, voice-only cut |
| ② Moodboard | Approval C, first half (steps 10–12) | Creative references, colour palette, 2–3 looks |
| ③ Storyboard | Approval C, second half (step 13) | One still per scene in the chosen look, with the cast |
| ④ Cost | Approval D (step 26) | Characters, product and locations locked; shot plan; brand-safety check; exact estimate |
| Film | Steps 27–30 | Shots generated, checked and repaired; voice, music, colour, captions, end card, every format |

## The form

### Required

| Field | Example |
|---|---|
| **What's the film about?** One line | "A Diwali film for our candle brand about coming home" |
| **Your brand**: upload a brand kit, *or* paste the website link | `brandkit.zip` / `https://brand.com` (the harness reads logo, colours, fonts, tone and products from the site and shows what it found for a yes/fix) |

### Optional (each shows its default)

| Group | Option | Default |
|---|---|---|
| **Format** | Length | 30 s (maximum 60 s) |
| | Where it will run | Instagram Reels |
| | Aspect ratios (any number) | Set by the platform (9:16 for Reels; 16:9 for YouTube) |
| | Quality | Standard (720p); Draft (480p, cheaper) or Premium (1080p) |
| | Cut-downs (a 15 s and a 6 s version of the same film) | Off |
| **Story** | Story style: emotional, funny, product-led, inspirational, educational | Chosen from the one-liner |
| | Tone: warm, premium, playful, bold, calm | From the brand kit |
| | Language(s) | English |
| | Key message | From the one-liner |
| | Call to action ("Shop now", "Visit…") | None |
| **People** | Cast: let us suggest / describe your own / upload a face (written consent required) / no people (product only) | Let us suggest |
| | Age, look, wardrobe, region | From the audience and story |
| **Product** | Product photos | From the kit or website |
| | Show the product: hero / in use / subtle / not at all | In use |
| | Label must be readable | Yes, if the product appears |
| **Look** | Use brand colours in the film | Yes |
| | Look references (images or links) | None; the moodboard proposes 2–3 |
| | Time of day, setting | From the story |
| **Sound** | Voice: voiceover / characters speak / wordless | Voiceover |
| | Voice type (age, gender, accent) | From the audience |
| | Music mood (or "no music") | From the tone |
| | Sonic logo (upload) | None |
| **Extras** | Hook in the first 2–3 seconds | On |
| | Captions burned in | On (most social video is watched muted) |
| | End card with logo and call to action | On |
| | Logo watermark during the film | Off |
| | Thumbnail / poster frame | On |
| **Safety** | Disclaimer text (e.g. "Conditions apply", "AI-generated", legal lines) and where it shows: end card / bottom of screen throughout / both | None; "AI-generated" is suggested where the platform or law requires it |
| | Things to avoid (competitors, topics, colours, words) | None |
| | Category rules (alcohol, health, finance, kids) | Detected from the product; brand confirms |
| | Approved claims only (no invented facts) | Always on, not a switch |
| **Budget** | Budget cap | None; the harness warns before any step would exceed it |
| | Retries allowed per shot | 3 |
| **Delivery** | File types | MP4 (H.264), one per aspect ratio |
| | Loudness | Platform standard (−14 LUFS for social) |

The form maps one to one onto `brief.md` ([template](../skills/brief-intake/references/brief-template.md)).

## The four approval screens

Every screen has the same frame: **what you're approving · your options · cost so far and estimate · Approve · Ask for changes (comment)**. A comment re-runs only that stage, then shows the screen again.

### ① Story
- 2–3 concept cards: the idea in one line, the feeling, the hook. Pick one (or combine two in a comment).
- Then the script as a simple scene list (what we see, what we hear), with a **play** button for the voice-only version.
- Can do: pick a concept, edit a line, change tone or length, switch the hook off, approve.

### ② Moodboard
- 2–3 looks, each a board of images with its colour palette and one line on the feeling ("warm candlelight against deep blue night").
- Brand colours shown beside each palette.
- Can do: pick a look, change colours, add a reference, approve.

### ③ Storyboard
- One still per scene, in order, with timing under each, plus the cast cards (each character's face and outfit).
- Can do: change a character, swap or redraw a frame, reorder scenes, move the product, approve.

### ④ Cost
- The price, what it buys (number of shots, seconds, formats, extras), the most it could cost if retries are needed, and the brand-safety summary (disclaimers placed, things avoided, claims checked).
- Can do: approve and generate, or reduce cost (shorter, Draft quality, fewer formats, no cut-downs) and see the new price at once.

## Cost, all the way through

| When | What the brand sees |
|---|---|
| After the form | A range ("₹X–Y for a 30 s film at Standard quality") |
| After the story | Narrower range (number of scenes known) |
| After the storyboard | Close estimate (shots and lengths known) |
| ④ Cost | Exact estimate from the providers' own price checks, plus the maximum with retries |
| Delivery | Actual spend against the estimate |

Billing: credits used + 10% ([pricing.md](pricing.md)).

## Changes after approval

The brand can change anything at any time. The harness shows **what will be redone, what stays, and the cost**, then waits for a yes.

| Change | Redone | Kept |
|---|---|---|
| Aspect ratio, captions, end card, disclaimer | Finishing only (free) | Everything else |
| Music or voice | Sound and finishing | Picture |
| One character | That character's images and the shots they're in | Story, look, other shots |
| The look | Moodboard onward | Story |
| The story | Everything after the form | The form |

## Music

| Source | Use | Why |
|---|---|---|
| **ElevenLabs Music** (same account as voices) | Default for brand films | Generated for the film; ElevenLabs states commercial clearance (on paid plans: confirm the plan before release) |
| **Pixabay Music** | Free fallback, chosen by hand | Free for commercial use, no attribution; no official API |
| **Brand's own track or sonic logo** | When supplied | The brand confirms it holds the rights |
| YouTube Audio Library | **Not for brand films** | Cleared for YouTube only; a brand film is commercial use. Private temp tracks only |

## What the brand never has to do

Write prompts · pick models · manage reference images · judge continuity · colour-match shots · mix sound · export formats. All of that is the harness's job, and every piece of it is checked ([director-eye](../skills/director-eye/SKILL.md)).
