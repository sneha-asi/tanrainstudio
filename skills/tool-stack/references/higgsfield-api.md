# Higgsfield API — verified facts

Tested against the live API on 2 Dec 2026 with the project key, including real generations. Sources: [docs.higgsfield.ai](https://docs.higgsfield.ai) (quickstart, authentication, requests, rate limits, billing, Seedance 2.0 reference-to-video) and free `estimate` calls. Re-check prices before quoting them to a client.

## Connection

| Item | Value |
|---|---|
| Base URL | `https://api.higgsfield.ai` |
| Auth header | `Authorization: Key <key_id>:<key_secret>` (legacy `hf-api-key` + `hf-secret` also accepted) |
| Bad key | `401 {"detail": "Invalid credentials"}` |
| No balance | `403 {"detail": "not_enough_credits"}` — nothing is created or charged |
| Idempotency | Send `Idempotency-Key` on every submit so a retried request isn't paid for twice |
| Where keys live | Never in code, files or the browser. In this cloud environment the network proxy injects the key; on a laptop it comes from `.env` |

## Request lifecycle

1. `POST /{model path}` with a JSON body → `{"status": "queued", "request_id", "status_url", "cancel_url", "expires_after": 604800}`.
2. Poll `GET /requests/{request_id}/status` (use the returned `status_url`) until a terminal state.
3. States: `queued`, `in_progress`, then terminal `completed`, `failed`, `nsfw`, `canceled`.
4. Results are URLs in the completed status: images `images[].url`, video `video.url`, audio `audio.url` / `audios[]`. **Download at once**: outputs are deleted 7 days after the request finishes.
5. Cancel: `POST /requests/{id}/cancel` (only before processing starts). Delete data: `DELETE /requests/{id}`.
6. Free price check: `POST /estimate/{model path}` with the same body.

**Billing:** `failed` and `nsfw` requests aren't charged; a request cancelled while queued is refunded.

**Limits:** concurrency and queue limits are per account and per model (see the Higgsfield Console). Over the concurrency limit, requests queue automatically. If the queue is full: `429 account_queue_full` with `Retry-After`, not charged. `503 admission_control_unavailable` means retry with backoff.

## Models (checked 2 Dec 2026)

| Pipeline use | Model path | Status for our key | Price (self-serve) |
|---|---|---|---|
| Characters | `higgsfield-ai/soul/v2/standard` | Available (real image generated) | $0.004 per image (0.05 credits) |
| Characters (older) | `higgsfield-ai/soul/standard` | Available | $0.094 per image (1.5 credits) |
| Locations, storyboard | `higgsfield-ai/soul/cinema` | Available (real image generated) | $0.004 per image |
| Action and dialogue shots | `bytedance/seedance-2.0/reference-to-video` | Available | Per output second: 480p $0.0804 · 720p $0.1735 · 1080p $0.4293 · 4k $0.8907 (higher with video input) |
| Text-only shots | `bytedance/seedance-2.0/text-to-video` | Available | Same per-second rates |
| Opening and establishing shots | `higgsfield/cinema-studio/4.0` | Available | Token-metered: ceil((input + output video seconds) × width × height × 24 / 1024) tokens |
| Props, product, edits, variations | Nano Banana Pro (`nano-banana-pro`) | **Disabled** (`503 model_disabled`) | — |
| **Edits, product labels (NBP stand-in)** | `kling-image/v4.0/edit` | Available, tested | $0.063 per image |
| Fast drafts, variations | `alibaba/qwen-image-3/edit` | Available, tested | $0.04 per image |
| New images (other) | `kling-image/v4.0/text-to-image` · `alibaba/qwen-image-3/text-to-image` · `ideogram/v4.0` · `recraft/v4.1/text-to-image` · `xai/grok-imagine-image-2.0` · `z-image/turbo` | Available (estimate) | $0.015–0.07 per image |
| Texture cleanup | Seedream 4.5 | **Not on the API** (`404 model_not_found`) | — |
| Last-resort edits | GPT Image 2 | **Not on the API** (`404 model_not_found`) | — |

**Measured:** Soul 2.0 completed in ~21 s, Soul Cinema in ~30 s (queued → completed, PNG download). With only a prompt, Soul 2.0 returned 1536×1152 (4:3) and Soul Cinema 1536×1536 (1:1), so **always send the aspect ratio** the film needs (parameter name per model page).

**Seedance 2.0 end-to-end test (2 Dec):** reference-to-video, 1 reference image (a Kling-edited product shot, passed straight from its Higgsfield URL), 5 s, 720p, 16:9, no audio. Completed in ~155 s; delivered H.264 1280×720, 24 fps, 5.04 s; cost $0.87.
- Held: the label text, legible and identical in all five check frames; no flicker or artefacts; steam and coffee as prompted.
- Drifted: camera angle (top-down reference → low three-quarter view), cup proportions slightly squatter, and a much stronger push-in than "very slow".
- **Lesson for the harness:** for product identity, attach the full product sheet (several angles, up to 9 images) rather than one image, and state the camera angle and the push-in distance explicitly.

Not used in harness v1, tested when first needed: Cinema Studio AI Cast, Cinema Studio video (estimate call works), Soul ID training (`POST /v1/custom-references`).

## Seedance 2.0 reference-to-video (input schema)

| Field | Rule |
|---|---|
| `prompt` | string, at least 1 character |
| `duration` | integer seconds, **4–15**, default 5 |
| `image_urls` | 1–**9** public image URLs, in order |
| `video_urls` | 1–**3** public video URLs (each trimmed to 15 s) |
| `audio_urls` | 1–**3** public audio URLs (2–15 s each, 15 s total) |
| `resolution` | `480p`, `720p` (default), `1080p`, `4k` |
| `aspect_ratio` | `16:9` (default), `4:3`, `1:1`, `3:4`, `9:16`, `21:9` |
| `generate_audio` | boolean, default true |

**References must be publicly reachable URLs**; `asset://` references are rejected, and an audio-only reference doesn't count. Don't mix the reference arrays with `image_url`, `end_image_url` or `video_url`.

## Nano Banana Pro stand-ins (tested 2 Dec 2026)

Same task on both: add the exact word "TANRAIN" in black serif to an existing cup image, keeping everything else identical. Both edit endpoints take `{"prompt", "image_urls": [public URL]}`.

| Model | Text | Preserved the original | Output | Time | Price |
|---|---|---|---|---|---|
| `kling-image/v4.0/edit` | Correct, follows the cup's curve | Yes: same angle, light, shadow, table; kept 4:3 | 2336×1760 | ~177 s | $0.063 |
| `alibaba/qwen-image-3/edit` | Correct | Partly: re-framed to a square, cup proportions changed | 1024×1024 | ~30 s | $0.04 |

**Routing while Nano Banana Pro is disabled:** product and prop plates, label work and the first step of the fix lane → **Kling Image 4.0 edit** (run in parallel; it's slow). Drafts and variations where framing can change → **Qwen Image 3 edit**. Seedream 5.0 Pro is listed in the catalog (`bytedance/seedream/v5.0/pro`) but didn't answer the estimate call; not tested.

## What this means for the pipeline

- **Plates need fetchable URLs.** In the MVP, images made in the pipeline are passed by their own Higgsfield links and the brand's own images go through Higgsfield's file upload; outputs are downloaded at once and the film's jobs deleted with `DELETE /requests/{id}` after delivery ([lld.md §8.3](../../../docs/lld.md#83-image-and-video-higgsfield)).
- **No Nano Banana Pro on the API today.** Use Kling Image 4.0 edit for product, prop and fix-lane work and Qwen Image 3 edit for fast variations (tested above).
- **Higgsfield output URLs are public** (CloudFront), so an image generated on Higgsfield can be passed straight to an edit or video call as a reference.
- **Seedance clips are 4–15 s.** Beats shorter than 4 s are generated at 4 s and trimmed in assembly.
- **Estimate before spend.** The `estimate` endpoint gives exact prices per request, so the step-26 credit estimate can be computed, not guessed.


## Harness adapter verification

The harness adapter still accepts `usd`, `price_usd`, or `cost` as candidate USD estimate fields and rejects a response with no recognized numeric price. Its completed-job parser is covered by mocked responses. A fresh estimate and completed status response for the harness have yet to be captured against the live API.
