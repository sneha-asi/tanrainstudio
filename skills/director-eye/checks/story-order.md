# Check — Story order and story clarity

Checks that the film tells its story in the right order and that a viewer can follow it. Story order is the most common failure in AI films: a planted element (a prop, a light, a wound) shows up before its moment, or the payoff never lands.

Runs at four points: before any prompt is sent (SO1–SO2), on the storyboard and every generated shot (SO3–SO5), and on the assembled film (SO6–SO8). Record format: [verdict-format.md](verdict-format.md).

## The setups register

`films/<film>/setups.csv`, exported by screenwriter at the script lock (step 6) from the setups and payoffs in `synopsis.md`:

```csv
element,keywords,intro_beat,payoff_beat
fairy lights,fairy lights;string of lights;bulbs,03-01,04-01
```

`keywords` are the words a prompt would use for the element. `intro_beat` is the first beat where it may be seen.

## Before spend

| ID | Check | Method | Sev |
|---|---|---|---|
| SO1 | `setups.csv` exists and lists every setup and payoff in `synopsis.md`, each with an intro beat that exists in the cue sheet. | CODE | BLOCK |
| SO2 | No image or video prompt for a beat before an element's `intro_beat` names that element, not even as "no X" (naming it primes the model). Locked text that names a beat-bound element is reported to the person, who decides — [tools/story_order_lint.py](../tools/story_order_lint.py). | CODE | BLOCK |

## On every storyboard frame and shot

| ID | Check | Method | Sev |
|---|---|---|---|
| SO3 | No element is visible in a frame before its `intro_beat`. | VISION | BLOCK |
| SO4 | At its `payoff_beat`, the element is visible and in the state the script gives it. | VISION | BLOCK |
| SO5 | **Beat contract:** every must-see action in the beat (from the script's action verbs, listed in the shot plan) is visible in the sampled frames, including its end state (e.g. "the lights are around **both** women"). | VISION | BLOCK |

## On the assembled film

| ID | Check | Method | Sev |
|---|---|---|---|
| SO6 | **Stranger test:** a vision model sees only the film's frames (2 per second), never the script, and writes what happens in one sentence per beat. Each sentence must match the beat outline's event for that beat. A wordless film fails if a stranger can't follow it. | VISION | BLOCK |
| SO7 | **Emotional arc:** the model rates the feeling of each beat (from the same frames, script unseen) on the premise's axis (e.g. fear → safety). The curve moves the way `beat-outline.md` plans it; a flat or reversed beat is listed. | VISION | WARN |
| SO8 | **Screen direction and eyelines** hold across cuts: characters keep their sides, and a look off-screen is answered by the next shot. | VISION | WARN |

**On fail:** shot-doctor classifies it as story order or action ([failure taxonomy](../../shot-doctor/references/failure-taxonomy.md)) and picks the repair. SO6 and SO7 failures on the assembled film go to the person with the stranger's sentences beside the beat outline: usually a missing or unclear shot, sometimes the script.
