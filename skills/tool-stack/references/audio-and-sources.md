# Audio tools and reference sources

Facts only. How voices, temp sound and the radio cut are produced: [sound-designer](../../sound-designer/SKILL.md). Research and reference sources: [research-tools.md](research-tools.md).

## ElevenLabs (voices)

| Use | Step | Input | Notes |
|---|---|---|---|
| Scratch voiceover | 7 | Script lines + `line-timing.md` | Needs the right length, not a good performance |
| Final voices | 28 | The locked voice prompt from each character's acting profile, plus the line | The voice prompt is pasted unchanged; see [locked-text.md](../../prompt-foundations/references/locked-text.md) |

- Directed delivery and multi-speaker features change often (the mid-2026 reference was "Studio 3.0"). Check current features before relying on one. `[UNVERIFIED — confirm before use]`
- **API (verified 2 Dec 2026):** base URL `https://api.elevenlabs.io`, key in the `xi-api-key` header (injected by the network proxy in the cloud environment, from `.env` on a laptop). `GET /v1/user` returns the plan and character usage.
- **Current plan: free, 10,000 characters a month.** A one-minute film is roughly 900–1,200 characters per voice pass, so scratch plus final voices fit. **Check the free plan's licence before client work:** brand films are commercial use, which may need a paid plan. `[UNVERIFIED — confirm before use]`
- Voice cloning of a real person needs that person's written consent. Festivals and producers check voice and likeness permissions.

## Music, SFX and ambience

| Source | Use | Licence notes |
|---|---|---|
| **ElevenLabs Music** (same account and key as voices; **API is paid-plan only**: free tier returns `402 paid_plan_required`, checked 2 Dec 2026; free-tier fallback: [sound-generation bed](../../sound-designer/references/elevenlabs-sound.md)) | Default music for brand films (steps 8, 29) | ElevenLabs states the music is cleared for commercial use on paid plans; confirm the plan before a brand film is released |
| **Pixabay Music** | Free fallback, picked by hand | Free for commercial use, no attribution; no official music API, so not automated |
| Brand's own track or sonic logo | When the brand supplies it | The brand confirms it holds the rights |
| YouTube Audio Library and royalty-free tracks on YouTube | Private temp timing only | Audio Library tracks are cleared for use on YouTube; a brand film is commercial use and runs elsewhere, so never in a delivered brand film. Scraping YouTube breaks its terms |
| Royalty-free SFX and ambience libraries | Temp and final SFX | Keep the licence file with the asset |
| Anything else ripped or downloaded | Private temp reference only | Never in a delivered, screened or submitted film; never in a public showing |

Every non-original audio asset that reaches the final mix needs a recorded source and licence (sound-designer keeps the log). Festivals require rights clearance.

## Reference and research sources

Pinterest, Cosmos, Are.na, trend pages and Firecrawl live in [research-tools.md](research-tools.md).

## Edit and finishing

| Tool | Use |
|---|---|
| **ffmpeg** | Technical assembly: conform, trim to cue sheet, join, mux audio, loudness, frame extraction for checks ([video-making](../../video-making/SKILL.md)) |
| **DaVinci Resolve** | Tan's creative edit, colour grade and mix |
