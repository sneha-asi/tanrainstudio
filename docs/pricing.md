# Pricing

**The user pays for the credits their film actually used, plus 10%.**

| Term | Meaning |
|---|---|
| Credits used | Every generation call to Higgsfield (images, edits, video) and voice generation, including retries, logged per call in `films/<film>/credits.jsonl` |
| +10% | The harness fee, on top of credits used |
| Estimate | Shown at step 26, before any video is generated: expected shots × expected attempts × credits per call, plus 10%. The user approves it (APPROVAL D) |
| Cap | The 3-attempt limit per shot also caps credits; a shot that hits the limit goes to the user instead of spending more |

**Bill = credits used × 1.10.**

Per-model prices: [tool-stack → higgsfield-api.md](../skills/tool-stack/references/higgsfield-api.md) (tested 2 Dec 2026). The harness never uses a stored price for a bill or an estimate: it asks Higgsfield's free `estimate` endpoint for each planned request.

| Example (self-serve prices, 2 Dec 2026) | Cost |
|---|---|
| Image (Soul 2.0, Soul Cinema) | $0.004 |
| Image edit (Kling Image 4.0) | $0.063 |
| Video, 720p (Seedance 2.0) | $0.1735 per second |
| A 30 s film, 5 shots, first try, plus ~20 images | about $5.29 used → **$5.81 billed** |
