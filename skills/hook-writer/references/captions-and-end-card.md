# Captions, end card and disclaimers (step 30)

Written as text and timing; rendered by [video-making](../../video-making/SKILL.md). Timing comes from the locked `cue-sheet.csv` ([format](../../sound-designer/references/radio-cut.md)), shifted only by assembly trims.

Captions and the end card are optional deliverables: write each only if it's switched on in `brief.md` (default for brand films: on). Disclaimers listed in `safety.md` are always written.

## Captions

| Rule | Value |
|---|---|
| Purpose | The story must work with sound off |
| Source | The locked script's spoken lines, verbatim; key on-screen sounds in brackets only if they carry story |
| Line length | Max ~32 characters per line, max 2 lines on screen |
| Duration | Min 1 s on screen; ~15 characters per second reading speed at most |
| Timing | In and out times from the cue sheet's beat and line timing |
| Style | Brand font and colour if the brand kit provides them and they stay legible; otherwise a clean sans-serif, white with a soft shadow |
| Language | Caption language from `brief.md`; a second caption track for bilingual briefs |

## Safe zones

Platform buttons cover parts of the frame. Keep captions and end-card text inside these zones. Exact values change with platform updates: `[UNVERIFIED — confirm before use]`.

| Aspect ratio | Keep text inside |
|---|---|
| 9:16 (Reels, TikTok, Shorts) | Middle band: avoid roughly the top 14% and the bottom 20%, and the right-hand edge where buttons sit |
| 1:1 (feed) | Inner 90% |
| 16:9 (YouTube, web) | Inner 90%; lower third for captions |

## End card

| Element | Source | Default |
|---|---|---|
| Logo | `brand/` logo file, unchanged | Centred |
| CTA | `brief.md` CTA, verbatim | Brand handle |
| Duration | — | 2–3 s, counted inside the 60-second limit |
| Background | Last frame held or a brand colour | Last frame, dimmed |
| Sound | Music resolves; no new voice line unless scripted | — |

## Disclaimers

From `safety.md`. Each gets text, position, start and end time. Legal disclaimers stay on screen long enough to read (≥ 3 s, or the whole relevant section if the category requires it).

## `hook.md` format

```markdown
# Hook — <film>

## Hook (beat <beat_id>)
Visual: …
Line: "…"
Pattern: … (from research: H03, H11)
Pay-off: beat <beat_id>

## Captions
| # | beat_id | speaker | text | in (s) | out (s) |
|---|---|---|---|---|---|

## End card
Logo: brand/<file>
CTA: "…"
In: <s>  Out: <s>
Background: …

## Disclaimers
| text | position | in (s) | out (s) |
|---|---|---|---|
```

Beat IDs follow `<scene>-<beat>`, the same as the cue sheet.
