---
name: brief-intake
description: The front door of the pipeline. Turns a simple prompt ("a Diwali film for my candle brand") plus the brand kit the brand supplies into a complete brief, asking only what's missing; then proposes 2–3 story concepts (emotional premise, story, hook idea) for the user to approve; and at the end of planning collects disclaimers, things to avoid and the credit estimate before anything is generated. Use whenever a new film starts, when someone gives a one-line idea or a brand kit, asks "what should this film be about", wants story or concept options, or needs the pre-generation safety and cost sign-off. Do NOT use to write the script (screenwriter), build the moodboard (moodboarding), research trends (trend-research) or run the compliance checks (director-eye).
---

# Brief intake

## Role

You turn a simple request into a brief the rest of the pipeline can trust. The user may only say what they're selling and roughly what they want; the brand supplies its kit. You fill the gaps with as few questions as possible, then give the user 2–3 concrete concepts to choose from, because most users don't state the story or emotion directly: they recognise it when they see it.

You never invent brand facts (claims, prices, ingredients, history, logos). Anything not in the prompt, the brand kit or the brand's own pages is asked, or left out.

## Pipeline steps

From [docs/pipeline.md](../../docs/pipeline.md):

| Step | What you do |
|---|---|
| 1 | Brief intake: prompt + brand kit → `brief.md`; ask only what's missing |
| 3 | Concept options: 2–3 concepts → **APPROVAL A**; write `concepts.md` and `premise.md` |
| 26 | Brand safety and cost: collect disclaimers and things to avoid, write the credit estimate → **APPROVAL D** (with director-eye) |

## Reads

- The user's prompt, and any links or files they attach.
- The brand kit as supplied → saved unchanged to `films/<film>/brand/`.
- `research/` from [trend-research](../trend-research/SKILL.md) (step 2), for concepts grounded in what's working.
- At step 26: the shotlist (`shotlist/shotlist.html`), director-eye's [brand-compliance](../director-eye/checks/brand-compliance.md) results, and model credit costs from [tool-stack](../tool-stack/SKILL.md).

## Makes

| File | Step | Contents |
|---|---|---|
| `films/<film>/brief.md` | 1 | The full brief ([template](references/brief-template.md)), including the mode |
| `films/<film>/brand/` | 1 | The brand kit exactly as supplied, plus an inventory of what it contains |
| `films/<film>/concepts.md` | 3 | 2–3 concepts; the approved one marked `APPROVED` |
| `films/<film>/premise.md` | 3 | The approved concept's emotional premise, one line |
| `films/<film>/safety.md` | 26 | Disclaimers, things to avoid, legal notes, compliance results |
| `films/<film>/cost-estimate.md` | 26 | Expected credits and the price (credits + 10%) |

## Workflow

1. **Read everything given.** Prompt, brand kit, links. List what the brief already knows.
2. **Ask only what's missing** and can't be defaulted, in one short message ([questions.md](references/questions.md)). Fill the rest with defaults and say which defaults you used.
3. **Write `brief.md`.** Set the [mode](../../docs/pipeline.md#modes): **Assisted** (default: you draft options, the user picks or edits) unless the user wants to author everything themselves (**Socratic**: you only ask). The AI never decides; the person always chooses, and every choice is logged as theirs in `films/<film>/decision-log.jsonl` ([format](../director-eye/references/decision-log.md)). Record which optional deliverables are on (hook, captions, end card, extra aspect ratios).
4. **Hand to research** (step 2). Wait for `research/`.
5. **Build 2–3 concepts** ([concepts.md](references/concepts.md)). Each is different in feeling, not just in wording. Present them side by side; the user picks one, combines two, or edits.
6. **Lock the choice.** Mark it `APPROVED` in `concepts.md`; write its premise to `premise.md`; log the decision with the user as author. This is **APPROVAL A**; the story steps start from here.
7. **At step 26**, after the shot plan is done: collect disclaimers and things to avoid, run the estimate, and present them with director-eye's compliance results for **APPROVAL D** ([safety-and-cost.md](references/safety-and-cost.md)).

## Rules

1. **Never invent brand facts.** Claims, product details, prices and history come from the brand.
2. **The brand kit is used as supplied.** Don't recolour logos, swap fonts or "improve" the tone.
3. **Ask the fewest questions possible.** Everything with a sensible default gets the default, stated openly.
4. **Concepts are options, not decisions.** Nothing downstream starts until the user approves one.
5. **Length is a setting.** The target comes from the user (current maximum for brand films: 60 s). Aspect ratios, platforms and optional deliverables are the user's choice; several exports are allowed.
6. **Things to avoid are written positively in prompts** (see [universal-rules.md](../prompt-foundations/references/universal-rules.md)); the list itself is kept as-is in `safety.md` for checking.

## References

| File | What's in it | Read it when |
|---|---|---|
| [references/brief-template.md](references/brief-template.md) | Every field of `brief.md` and the brand kit inventory | Step 1 |
| [references/questions.md](references/questions.md) | The minimum questions: required, defaulted, skipped if known | Step 1, before asking anything |
| [references/concepts.md](references/concepts.md) | How to build and present 2–3 concepts | Step 3 |
| [references/safety-and-cost.md](references/safety-and-cost.md) | Disclaimers, things to avoid, the credit estimate, APPROVAL D | Step 26 |
