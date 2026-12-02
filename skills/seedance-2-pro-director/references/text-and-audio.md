# Text and audio layers

## 1. On-screen text

Use it only when the shot calls for it: a logo, a sign, a subtitle, a caption, a slogan, a speech bubble, UI text. Video models break long or unusual text, so:

- Keep it short, in common words, in the standard alphabet of the language requested.
- No rare words, complex symbols, long sentences or unusual punctuation.
- Spell out the exact text; never rely on the model to infer it.
- Always state timing, screen position, entrance style, colour and font style.
- If the user asks for long text, shorten it or split it across shots.

**Slogan**
> Display the text "[TEXT]" at [timing], positioned at [screen position]. The text appears with [entrance style], in [font style], [colour], with [size and layout]. The text stays sharp, simple and readable.

**Subtitles**
> Display clean subtitles at the bottom-center of the frame. The subtitle text reads: "[TEXT]". The subtitles are synchronized with the spoken line, in simple white sans-serif text with a subtle black shadow.

**Speech bubble**
> Character A says, "[SHORT LINE]". A clean speech bubble appears near Character A's head, in the upper-left area, with simple readable text.

Text that must be printed on a prop (a note, a label, a photo caption) belongs on the prop plate, made in the image stage, not generated in the video. See [`../../lira-image-prompts/SKILL.md`](../../lira-image-prompts/SKILL.md).

## 2. The audio layer

Add an Audio line whenever sound serves the shot: ambience, Foley, effects, dialogue, a music cue, or silence. The film's sound design is built separately (sound-designer), so the generated audio is mainly a guide track and lip-sync driver; it should still be right.

**Write sound concretely:** rain hitting metal; distant traffic hum; a low motor drone; fabric rustle; a single briefcase click; a sub-bass pulse entering in the final second.

**No designed sound needed:**
> Audio: quiet room tone, no music, only subtle breathing and fabric movement.

The house default (ambient effects only, no music, no subtitles) is in [style-block.md](style-block.md); the style prefix's Audio line overrides it.

## 3. Dialogue

- Keep lines short. State the speaker, the timing inside the shot, and whom the line is aimed at.
- Paste the speaker's locked **voice prompt** from `characters/<name>/acting-profile.md` verbatim with their line. Silent characters get no voice prompt. Rules: [`../../prompt-foundations/references/locked-text.md`](../../prompt-foundations/references/locked-text.md).
- The line's timing comes from its slot in `cue-sheet.csv`, so the generated line matches the radio cut.
- Subtitles only if the film uses them (captions are an optional deliverable in `brief.md`).

> Character A whispers at 5 seconds, directly to Character B: "Stay here." [Voice prompt, verbatim.]

Chinese-prompt dialogue rules (one line per close-up, interruptions, lines from bokeh): [chinese-prompt-patterns.md](chinese-prompt-patterns.md) §5.
