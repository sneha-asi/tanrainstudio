# Camera–emotion sync

**The camera is the emotional double of the focal character.** Movement, lens and duration are chosen by that character's state, not by what looks "cinematic". Anger gets nervous handheld. Calm gets smooth handheld breathing. Shock freezes. This is the most-violated rule in AI video; state it explicitly in every prompt.

The focal character's state for the shot comes from acting-director's beats for that shot. The Chinese lines below are prompt-ready; the English column says the same thing for English prompts.

## 1. Emotion → camera movement

| Focal character's state | Camera | Chinese prompt line |
|---|---|---|
| **Anger, rage, tension, on edge** | Handheld breathing, jittery and unstable: broken rhythm, small irregular vertical and horizontal twitches. | `摄影机不安、紧张——画面有较明显的呼吸式漂移、上下微抖、左右轻摆。手持摄影，画面带有不规则的呼吸节奏。禁稳定器。` |
| **Calm, control, confidence** | Handheld breathing, smooth: steady rhythm, regular micro-movement. | `摄影机平稳、流畅、克制——只剩下极细微的、规律的呼吸式微动。手持摄影但呼吸感极微。禁稳定器。` |
| **Sadness, vulnerability** | Handheld, slow and low: slower breath rhythm, a slight downward drift. | `摄影机缓慢、低位手持——呼吸节奏放慢，画面有极轻微的下沉感。` |
| **Shock, revelation** | Static, then a very slow push-in or pull-out: a hard freeze at the start, then barely perceptible movement. | `镜头开始严格静止——0.5秒后开始极缓慢推进/拉远（push-in/pull-out），整段移动距离不超过15厘米。` |
| **Action** | 60 fps, 180° shutter: clean motion, blur only within the shutter. | `60fps流畅运动，180°快门运动模糊，禁止超出快门范围的拖影。` |
| **Final beat, verdict** | 0.3–0.5 s top-shot freeze: straight down from above, time stops. | `严格正上方俯拍（top-shot）。0.3-0.5秒freeze frame。所有人物位置冻结。时间静止。` |

## 2. Emotion changing inside one take

When the state changes across one continuous take (e.g. rage → control), the camera changes with it. Write it in phases and tie each phase to the numbered acting beats (① ② ③ …) so the model knows when to shift.

```
⚠️镜头开始（步骤①②阶段，角色A怒气）：摄影机⚠️明显手持、不安、紧张——画面有明显的呼吸式漂移、上下微抖、左右轻摆。

⚠️随角色A情绪逐步缓和（步骤③④⑤）：摄影机的不安⚠️逐渐减弱——呼吸式漂移幅度变小，左右晃动减少，画面开始稳定。

⚠️镜头结尾（步骤⑥⑦，角色A稳定）：摄影机⚠️变得平稳、流畅、克制——只剩下极细微的、规律的呼吸式微动。
```

English equivalent: *At the start (beats 1–2, A in rage) the handheld camera is restless, with visible breathing drift and small vertical twitches. As A calms (beats 3–5) the drift gradually shrinks. By the end (beats 6–7, A in control) only a faint, regular breathing movement remains.*

## 3. Lens

| Use | Lens | Aperture |
|---|---|---|
| Extreme tight emotional close-up (forehead to chin fills the frame) | 85mm or 100mm | F1.4 |
| Mid dialogue, two-shot | 50mm | F2.0–F2.8 |
| Wide, establishing | 35mm | F4–F5.6 |
| Insert, object detail | 50mm or 85mm, focus locked on the object | F1.4 |
| Macro (pores, droplets, fabric) | 45mm macro | F2.8 |

Every prompt using a wide or fast lens rules out optical distortion (the line is in [style-block.md](style-block.md)).

Shallow depth of field on tight inserts and emotional close-ups: F1.4 and a locked focal plane:
```
⚠️焦平面严格锁定在 [object/character] 上——绝对禁止焦点漂移、绝对禁止 rack focus、绝对禁止 autofocus 跳变。
```

## 4. Dolly and track

For very slow moves (inserts, device close-ups), give the exact distance and time:
```
整个7秒内摄影机后移总距离仅约10-15厘米。速度慢到几乎察觉不到。禁zoom变焦，禁突然推拉。
```

Never write "zoom". Always write physical movement: dolly, track, crane, push-in, pull-out.

## 5. Shot durations

| Shot type | Duration |
|---|---|
| Hard-cut intro, flash establishing (split-second wide) | 0.3–0.5 s (a fraction of a second, not 1 s) |
| One mid-length dialogue line | 3–7 s |
| Wordless reaction with an emotional arc | 5–10 s |
| Insert, wide, freeze | 0.3–2 s |
| Emotional close-up with a full arc (5–7 beats) | 8–15 s |

These are craft defaults. When a shot's length is fixed by the cue sheet, the cue sheet wins; use this table to decide how a slot divides into internal cuts. One prompt is at most 15 s (model limits: [`../../tool-stack/references/video-models.md`](../../tool-stack/references/video-models.md)).

## 6. Copy-paste camera blocks

### Extreme tight close-up of dialogue (85mm, F1.4)
```
机位：⚠️85mm（或100mm）长焦，⚠️F1.4极浅景深，⚠️[角色]⚠️严格的极致大特写（strictly extreme tight close-up）——构图严格"额头到下巴填满画幅"，[角色]的脸⚠️必须占据画面绝大部分。
⚠️⚠️⚠️摄影机⚠️严格手持，全程明显的呼吸式漂移和微动——⚠️真实摄影师贴身跟拍的呼吸感、心跳感。⚠️摄影机⚠️主动跟随[角色]的脸部运动——头部任何细微的转动、抬起、下沉、目光移动，摄影机都微微跟随调整构图。
摄影机位置：[east/west/south/north of the character].
背景：⚠️完全虚化为模糊色块和柔光斑——所有细节都强烈散焦。
动作：[step-by-step beats].
⚠️⚠️⚠️微表演细节（actor performance micro-beats）：[from acting-director]
```

### Insert on a prop (focus locked)
```
机位：50mm/85mm 大光圈定焦，⚠️F1.4极浅景深，⚠️焦平面从镜头第1帧到最后1帧严格锁定在[object]上——绝对禁止焦点漂移、rack focus、autofocus跳变。
⚠️清晰度规则：画面中⚠️只有[object]绝对清晰锐利，所有其他元素强烈散焦虚化为模糊色块和柔光斑（heavy bokeh）——背景永远模糊。
摄影机[angle]。⚠️⚠️⚠️dolly out运动幅度极小：整个X秒内总位移仅约10-15厘米——速度慢到几乎察觉不到。禁zoom，禁突然推拉。
```

### Split-second establishing flash
```
机位：35mm广角，全景/远景（wide shot / establishing shot）。⚠️持续时间⚠️严格约0.3-0.5秒（split-second flash establishing shot——只是瞬间空间定位的闪现，不是完整构图镜头）。整体空间构图——[positions of all key elements].
动作：[moment]——⚠️0.3-0.5秒后⚠️立刻硬切（hard cut）到镜头2——无过渡、无淡出、无停留。
```

### Top-shot freeze finale
```
【镜头N（最后）】
机位：严格正上方俯拍（top-shot）。0.3-0.5秒freeze frame。
背景：严格匹配[location].
动作：所有人物位置冻结。时间静止。
```

## 7. Forbidden moves

- `禁zoom变焦`: physical camera movement only.
- `禁稳定器`: handheld means visible handheld breathing.
- `禁抖动（除手持呼吸感）`: no shake beyond intentional handheld breathing.
- `禁过度运动`: don't oversell the move; an intimate script gets an intimate camera.
