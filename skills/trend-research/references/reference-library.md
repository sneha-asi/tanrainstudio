# Reference library

A broad private library of visual references. moodboarding narrows it into boards at steps 10–12; you collect widely.

## Layout

```
films/<film>/research/references/
├── mood/          overall feeling, atmosphere
├── colour/        palettes, subject-less colour fields
├── light/         light quality, time of day
├── locations/     places and their behaviour
├── styling/       clothes, hair, props (no faces of real people as character references)
├── composition/   framing, camera position, movement
└── index.csv      one row per file
```

The folders mirror moodboarding's boards so references move straight into them.

## `index.csv` columns

| Column | Meaning |
|---|---|
| `file` | Path inside `references/` |
| `folder` | mood / colour / light / locations / styling / composition |
| `tags` | 3–6 words: subject, mood, colour, light |
| `temperature` | warm / cool / neutral (moodboarding's fastest filter) |
| `source_url` | Where it came from |
| `owner` | Creator or site, if known |
| `licence` | As stated, or `unknown` |
| `date_collected` | |
| `brand_owned` | yes / no: only `yes` may ever be a generation reference |

## Rules

1. **Collect widely.** 50–150 references per film is normal; moodboarding will cut most of them.
2. **Start with the user's own boards.** They're the closest to their taste.
3. **No real people as character references.** Styling references may show people; they're tagged for clothes and light, never for faces.
4. **Private storage only.** The library stays in `research/`; it's never shared, published or shown in a demo.
5. **Delete anything untraceable** (no source URL).
