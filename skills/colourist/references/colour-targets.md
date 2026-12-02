# Colour targets, thresholds and the film-wide pass

## Measuring colour

Colour is measured in **CIE Lab** on five frames per clip (5–95% of its length):

| Value | Means |
|---|---|
| L | Brightness, 0 (black) to 100 (white) |
| a | Green (−) to red (+) |
| b | Blue (−) to yellow (+) — the warm/cool axis |
| contrast | Spread of L |

Distance between two measurements is **Delta E** (CIE76): about 2.3 is just noticeable, 5 is clear side by side, above 10 looks like a different scene.

## Targets

`grade/targets.json`, one entry per beat:

```json
{"beat": "02-01", "source": "storyboard/lookA_02-01.png", "L": 11.8, "a": 3.1, "b": -13.0, "contrast": 11.4, "light_change_in": true, "why": "torch dies"}
```

`light_change_in: true` marks a cut where the story changes the light, so a jump into this beat is planned.

## Thresholds *(tune)*

| Check | Threshold | Calibration (stargazing test, 2 Dec 2026) |
|---|---|---|
| G19 shot vs beat target | ΔE ≤ 12 (WARN) | Raw shots: 2.7–7.9. Shot 02-01 at 7.8 looked visibly greyer than its board; after matching, 3.2 |
| F7 across a cut | ΔE ≤ 10 unless `light_change_in` (WARN) | 02→03 (same path): 3.2. 03→04 (path to hilltop, lights to stars): 11.7, a planned change |

Night scenes have low L, so small absolute shifts read large. Look at the frames before tightening a threshold.

## Matching

`tools/colour_match.py` moves the shot's Lab mean and spread toward the target (Reinhard transfer) at a chosen strength, and writes it as a 33-point `.cube` LUT:

```bash
python colour_match.py clips/02-01.mp4 storyboard/lookA_02-01.png --cube grade/02-01.cube --strength 0.6
ffmpeg -i clips/02-01.mp4 -vf lut3d=grade/02-01.cube -c:a copy grade/02-01_matched.mp4
```

## Film-wide pass

After every shot is matched and before export:

```bash
# one look LUT for the whole film (built once from the colour board, or the person's own .cube)
ffmpeg -i assembly.mp4 -vf "lut3d=grade/look.cube,noise=alls=5:allf=t" -c:a copy assembly_graded.mp4
```

`noise=alls=5:allf=t` adds light moving grain, which hides the too-clean surface of AI video and ties shots from different generations together. Keep it at or below 6 for 720p.
