# Brief template

Saved as `films/<film>/brief.md` at step 1. It is filled from the brand's form ([brand-experience.md](../../../docs/brand-experience.md#the-form)), one field per form option. Every downstream skill reads it. Fields marked *default* are filled automatically if the user doesn't say otherwise; say which defaults were used.

```markdown
# Brief — <film>

Mode: Assisted | Socratic                (default: Assisted)
Original prompt: "<the user's words, verbatim>"

## Brand
- Brand name:
- What the brand is, in one line (from the brand kit or the brand's own pages):
- Tone of voice (from the brand kit):
- Brand kit: see brand/ (inventory below)
- Source: brand kit upload / website link (what was read from the site, confirmed by the brand)
- Use brand colours in the film: yes / no   (default: yes)

## Product
- Product or service featured:
- Facts we may state (only from the brand):
- Facts we must NOT state or imply:
- Product lock needed: yes / no        (yes if the product appears on screen → product-lock, step 17)
- Show the product: hero / in use / subtle / not at all   (default: in use)
- Label must be readable: yes / no    (default: yes if shown)

## Audience and message
- Audience (who, where they watch):
- Key message (one sentence):
- Call to action (CTA):               (default: none / brand handle on the end card)
- Occasion or campaign, if any:
- Story style:                        (emotional / funny / product-led / inspirational / educational; default: from the one-liner)
- Tone:                               (default: from the brand kit)

## Cast
- Cast: suggest / brand's description / uploaded face (written consent on file) / no people   (default: suggest)
- Age, look, wardrobe, region:        (default: from audience and story)

## Format
- Length:                             (target; default 30 s for social, 60 s for a brand story; current maximum 60 s)
- Platform(s):                        (default: Instagram Reels)
- Aspect ratio(s):                    (default: 16:9; 9:16 if the platform is vertical-first; several allowed)
- Quality:                            (Draft 480p / Standard 720p / Premium 1080p; default: Standard)
- Cut-downs:                          (e.g. 15 s, 6 s; default: none)
- Language(s) and voice:              (default: English, voice-over; or characters speak / wordless)
- Voice type:                         (default: from the audience)
- Music:                              (mood, or no music; default: from the tone; source rules in tool-stack audio-and-sources)
- Sonic logo:                         (upload / none)
- Deliverables:                       (optional, default all on; switch any off)
  - Hook (first 2–3 s): yes / no
  - Captions, burned in: yes / no
  - End card (logo + CTA): yes / no
  - Extra aspect ratios: <list> / none
  - Logo watermark during the film: yes / no   (default: no)
  - Thumbnail / poster frame: yes / no   (default: yes)

## Must-haves and limits
- Must include:
- Things to avoid:                    (topics, visuals, words, colours, competitor references)
- Disclaimers required:               (text, and where: end card / on screen throughout / both; filled or confirmed at step 26)
- Legal or category notes:            (e.g. health claims, alcohol, finance)
- AI disclosure required: yes / no

## Budget
- Budget cap:                         (default: none; warn before any step would exceed it)
- Retries allowed per shot:           (default: 3)

## Defaults used
- <list every field filled by default>
```

## Brand kit inventory

Written to `films/<film>/brand/README.md`. The files themselves are stored exactly as supplied.

| Item | Present? | File | Notes |
|---|---|---|---|
| Logo (primary, light, dark) | | | Clear space, minimum size, misuse rules if given |
| Colours | | | Hex or Pantone as given; **colour words** for prompts are added by moodboarding and locked in [locked-text.md](../../prompt-foundations/references/locked-text.md) |
| Fonts | | | For captions and the end card only; video models don't render brand fonts |
| Tone of voice | | | |
| Product photos | | | Feed product-lock (step 17) |
| Past campaigns / do's and don'ts | | | |
| Music or sonic logo | | | Licence status |

Anything missing is noted, not invented. If a missing item is needed (e.g. no logo for the end card), ask.
