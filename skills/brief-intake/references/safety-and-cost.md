# Brand safety and cost (step 26)

The last stop before money is spent. Runs after the shot plan is complete and costume-passed. Ends with **APPROVAL D**.

## 1. Disclaimers and things to avoid

Show the user what's already in `brief.md` and ask them to add or confirm:

| Item | Examples | Where it ends up |
|---|---|---|
| **Disclaimers** | "Results may vary", "Drink responsibly", "AI-generated" | On-screen text in the final cut, rendered by [video-making](../../video-making/SKILL.md) with timing from [hook-writer](../../hook-writer/SKILL.md) |
| **Things to avoid** | No alcohol on screen, no red, no children, no competitor logos | Written **positively** into the affected prompts (see [universal-rules.md](../../prompt-foundations/references/universal-rules.md)): "a plain unbranded glass of water", not "no alcohol"; checked again by director-eye |
| **Legal notes** | Category rules for health, finance, alcohol | Checked by director-eye's [brand-compliance](../../director-eye/checks/brand-compliance.md) |

Saved to `films/<film>/safety.md`:

```markdown
# Safety — <film>
## Disclaimers (text, where, how long on screen)
## Things to avoid (as the user wrote them)
## How each is applied (prompt changes, by shot)
## Compliance results (from director-eye, step 26)
```

If a thing to avoid changes a prompt, the change goes through [seedance-2-pro-director](../../seedance-2-pro-director/SKILL.md); locked text is never reworded to fit it. If it conflicts with locked text (e.g. "no red" vs a red locked outfit), stop and ask the user which wins.

## 2. Credit estimate

Pricing: **credits used + 10%** ([docs/pricing.md](../../../docs/pricing.md)).

Saved to `films/<film>/cost-estimate.md`:

| Line | How it's counted |
|---|---|
| Plates already generated | Actual credits from `credits.jsonl` |
| Video shots | Number of prompts × expected attempts (default 1.5, max 3) × credits per clip for the model and duration |
| Final voices and sound | Lines × credits per line |
| Research and other paid calls | Actual credits from `credits.jsonl` |
| **Total credits (estimate)** | Sum |
| **Price** | Total × 1.10 |
| **Ceiling** | Every shot at 3 attempts, × 1.10 |

Per-request prices come from Higgsfield's free `estimate` endpoint ([higgsfield-api.md](../../tool-stack/references/higgsfield-api.md)); never from a stored table.

## 3. APPROVAL D

Present in one screen: the shot plan summary, compliance results, disclaimers, things to avoid and how they were applied, and the estimate with its ceiling. Generation (step 27) starts only when the user says go.
