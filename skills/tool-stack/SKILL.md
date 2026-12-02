---
name: tool-stack
description: The single reference for which outside tool or AI model each TanRain pipeline step uses, and every model's facts — what it's for, parameters, aspect ratios, reference limits, durations, and the fixed fix-lane order. Covers Higgsfield Soul 2.0, Soul Cinema, Cinema Studio AI Cast and Cinema Studio video, Nano Banana Pro, Seedream 4.5, GPT Image 2, Seedance 2.0, Kling, ElevenLabs, licensed music libraries, Firecrawl, Cosmos, Pinterest, DaVinci Resolve and ffmpeg. Use it WHENEVER someone asks "which model do I use for this", "can Soul 2.0 do 21:9", "how many references does NBP take", "what's the edit order", "how long can a Seedance clip be", or when another skill needs a model fact. Do NOT use it to write the prompt itself (use lira-image-prompts for images, seedance-2-pro-director for video) or for shared prompt rules (use prompt-foundations).
---

# Tool stack

## Role

This skill is the one place where tools and models are described. Prompt-writing skills say *how* to write for a model; this skill says *which* model, and what that model can and can't do. When a model changes, update it here and nowhere else.

Higgsfield facts were tested on 2 Dec 2026 ([higgsfield-api.md](references/higgsfield-api.md)). Facts about tools not used in harness v1 are confirmed when the build first uses them ([build plan](../../docs/build-plan.md)).

## Pipeline steps

All steps. The routing table below maps each step to its tool. Step numbers follow [docs/pipeline.md](../../docs/pipeline.md).

## Routing table

| Step | Job | Tool | Fallback / notes |
|---|---|---|---|
| 1, 3 | Brief intake and concept options | Claude (Opus 5.5) with the brief-intake skill | — |
| 2 | Research: trends, working hooks, references | **Firecrawl** (scrape, crawl, search), Pinterest, Cosmos, platform trend pages | See [research-tools.md](references/research-tools.md) |
| 3–6 | Premise questions, synopsis, beat outline, scenes, timing, .docx | Claude (Opus 5.5) with the moodboarding and screenwriter skills | — |
| 7 | Scratch voiceover | ElevenLabs | The user's own recorded voice |
| 8 | Temp music, SFX, ambience | ElevenLabs Music (brand films), Pixabay Music (free fallback), royalty-free SFX libraries; YouTube for private timing only | Licence check before anything leaves the temp mix (see [audio-and-sources.md](references/audio-and-sources.md)) |
| 9 | Radio cut assembly | Any DAW, or ffmpeg | — |
| 11 | Reference collection for boards | Cosmos, Pinterest | Are.na, Unsplash, image search |
| 18 | Master identity sheet | **Soul 2.0** master; other views as **Kling Image 4.0** edits of it (tested). Cinema Studio **AI Cast** once tested (milestone M4) | Edits of one master hold the face; new generations don't |
| 18–19 | Character plates: outfits, accessories worn, states, faceless anchor | Higgsfield **Soul 2.0** with Soul ID | Widescreen (21:9) character frames → Soul Cinema with the Soul ID |
| 19–20 | Variations of characters, locations, props | **Nano Banana Pro** | API today: **Qwen Image 3 edit** (fast) or **Kling Image 4.0 edit** (keeps the original), see [higgsfield-api.md](references/higgsfield-api.md) |
| 20 | Location plates | Higgsfield **Soul Cinema** | Other angles: harness → Kling Image 4.0 edit with the new layout spelled out; manual → GPT Image 2 view change or NBP |
| 20 | Prop plates | **Nano Banana Pro** | API today: **Kling Image 4.0 edit** (exact label text, tested); GPT Image 2 is not on the Higgsfield API |
| 18–20 check fail | Fix lane | **NBP** edit → **Seedream 4.5** texture pass → **GPT Image 2** last resort. API today: **Kling Image 4.0 edit** → regenerate | A rebuild is a regeneration in the original Soul model, not an edit |
| 27 | Opening and establishing shots | Higgsfield **Cinema Studio** (video); harness v1: Seedance 2.0 until Cinema Studio passes the smoke test | — |
| 27 | Action and dialogue shots | **Seedance 2.0** (reference-to-video) | — |
| 28 | Final voices | ElevenLabs, from the locked voice prompts | — |
| 29 | Final sound design and mix | DAW | DaVinci Resolve (Fairlight) |
| 30 | Technical assembly: conform, join, mux, loudness, frame extraction | ffmpeg (video-making skill) | — |
| 30 | Creative edit, colour grade, final mix | DaVinci Resolve (the user) | — |
| 26 | Brand safety and credit estimate before generation | Claude with director-eye and brief-intake; credits from `credits.jsonl` | Billing: [docs/pricing.md](../../docs/pricing.md) |
| 31 | Pitch deck | PowerPoint (.pptx) via the pptx skill | — |

## Rules

1. Aspect ratio, resolution, quality, duration and identity locks (Soul ID) are platform parameters, set in the tool, never in prompt prose. See [prompt-foundations](../prompt-foundations/references/universal-rules.md) §4.
2. The project's aspect ratio is one decision, written in the style prefix's Technical line. Every plate and clip uses it unless a shot is deliberately different.
3. The fix lane order never changes: NBP first, Seedream 4.5 only for textures, GPT Image 2 last. While NBP is disabled on the Higgsfield API and Seedream 4.5 / GPT Image 2 aren't offered there, the harness uses Kling Image 4.0 edit, then regenerates.
4. Prices and model versions change monthly. Anything presented to someone else (a budget, a deck) is re-checked on the day.
5. **Log every generation call.** Each call to Higgsfield or ElevenLabs, retries included, appends one line to `films/<film>/credits.jsonl`: `{"step", "target", "attempt", "tool", "model", "credits", "time"}`. The bill is credits used + 10% ([docs/pricing.md](../../docs/pricing.md)).

## References

| File | What's in it | Read it when |
|---|---|---|
| [references/image-models.md](references/image-models.md) | Soul 2.0, Soul Cinema, Cinema Studio AI Cast: purpose, quality, aspects, references, identity locks | Choosing or configuring a generation model for a plate |
| [references/edit-models.md](references/edit-models.md) | Nano Banana Pro, Seedream 4.5, GPT Image 2: roles, parameters, the fix-lane order | Fixing a plate, making variations, or generating with exact in-image text |
| [references/video-models.md](references/video-models.md) | Seedance 2.0, Higgsfield Cinema Studio, Kling: modes, durations, references, aspect ratios, known behaviour | Choosing a video model or mode, sizing a shot |
| [references/higgsfield-api.md](references/higgsfield-api.md) | Verified API facts: auth, request lifecycle, model paths and availability, prices, Seedance 2.0 input limits | Writing or debugging the harness's Higgsfield adapter, estimating credits |
| [references/audio-and-sources.md](references/audio-and-sources.md) | ElevenLabs, music and SFX sources, licensing, edit and finishing tools | Voices, temp music, assembly |
| [references/research-tools.md](references/research-tools.md) | Firecrawl, Pinterest, Cosmos, Are.na, trend and ad-library sources; terms-of-service and inspiration-only rules | Research (step 2), references for the boards (step 11) |
