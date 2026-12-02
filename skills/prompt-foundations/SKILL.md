---
name: prompt-foundations
description: The shared rules every image and video prompt in the TanRain pipeline follows, and the registry of locked text (style prefix, wardrobe locked phrases, voice prompts, identity descriptors) with the exact order prompts are assembled in. Use it WHENEVER any skill writes, assembles, reviews or repairs a generation prompt — "assemble the prompt for shot 3", "where does the locked phrase go", "can I reword the style prefix", "why did the costume drift", "check this prompt against the rules". Other prompt skills (lira-image-prompts, seedance-2-pro-director, character-developer, costume-designer, acting-director) link here instead of restating these rules. Do NOT use it to choose a model (use tool-stack), to write model-specific prompt craft (use lira-image-prompts or seedance-2-pro-director), or to create the locked text itself (each owner skill does that).
---

# Prompt foundations

## Role

This skill holds the two things every prompt in the pipeline shares: the **universal rules** (how any generation prompt is written, whatever the model) and the **locked-text registry** (which text is fixed, who owns it, and where it goes in a prompt). It produces nothing on its own. Every prompt-writing skill applies it, and director-eye checks against it.

Keeping these in one place is what stops the film drifting: if five skills each restated "never paraphrase the locked phrase", one of them would eventually say it differently.

## Pipeline steps

Applies at every step that writes a prompt: 14–16 (plates), 19–22 (shot prompts, performance layer, costume pass, generation and repair). See [docs/pipeline.md](../../docs/pipeline.md).

## Reads

- `films/<film>/style-prefix.md` (moodboarding, step 12)
- `films/<film>/wardrobe-bible.md` (costume-designer, step 15)
- `films/<film>/characters/<name>/acting-profile.md` (acting-director, step 16)
- `films/<film>/characters/<name>/brief.md` and the master identity sheet descriptors (character-developer, steps 14 and 18)

## Makes

Nothing directly. It defines how the other skills assemble prompts.

## Workflow

1. Before writing any prompt, read [universal-rules.md](references/universal-rules.md) once per session.
2. Collect every piece of locked text the prompt needs from its owner file (see [locked-text.md](references/locked-text.md)). Copy it character for character.
3. Assemble the prompt in the order given in locked-text.md for that prompt type (image, video EN, video ZH).
4. Write the shot- or plate-specific parts with the owning skill's craft (lira-image-prompts for images, seedance-2-pro-director for video).
5. Before sending, run the locked-text check at the end of locked-text.md.

## Rules

1. Locked text is pasted, never paraphrased, shortened, translated per prompt or "improved".
2. When a universal rule and a skill's own rule disagree, the universal rule wins unless the skill names the exception explicitly (for example, edit prompts may ask for removal).
3. The style prefix beats any skill's default look. Skill defaults apply only where the prefix is silent.

## References

| File | What's in it | Read it when |
|---|---|---|
| [references/universal-rules.md](references/universal-rules.md) | The rules every generation prompt follows, with the allowed exceptions | Before writing or reviewing any prompt |
| [references/locked-text.md](references/locked-text.md) | What's locked, who owns it, where it's stored, how it's translated, and the assembly order for each prompt type | Every time you assemble a prompt or a prompt fails a continuity check |
