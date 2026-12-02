# Style block

The look of every video prompt comes from one place: the **style prefix** that moodboarding locks at step 12 (`style-prefix.md`). This file says where it goes in a prompt and what fills the gaps it leaves.

## 1. The style prefix comes first

- **English prompts:** the style prefix is the first block, verbatim.
- **Chinese prompts:** the prefix's Chinese rendering is the `风格：` section, verbatim (position: [chinese-prompt-patterns.md](chinese-prompt-patterns.md)).
- The Chinese rendering is translated **once**, stored next to the English prefix, and reused unchanged. Never translate it per prompt. Rules for all locked text: [`../../prompt-foundations/references/locked-text.md`](../../prompt-foundations/references/locked-text.md).
- **Never override the prefix.** Palette, lighting character, camera grammar, texture, period and acting register belong to it. If a shot seems to need something the prefix contradicts, flag it to the user; don't quietly change it.
- **No borrowed names.** Don't add cinematographers, directors or films the prefix doesn't name (moodboarding's rule: a borrowed name is the algorithm wearing a credit).
- **No palette tables here.** Colour proportions come from the colour board through the prefix's Color line.

## 2. Neutral technical baseline (only where the prefix is silent)

These keep any film physically believable without imposing a look. Use a line only if the style prefix doesn't already decide that field. If there's no style prefix yet, say so to the user and use only this baseline.

| Field | Baseline (English) | Baseline (Chinese) |
|---|---|---|
| Realism | Photoreal, unless the prefix chooses a stylised look. Not a 3D-render or game-cutscene look. | `超写实——禁3D渲染，禁游戏引擎，禁游戏CG过场质感。` |
| Lens physics | Physical cinema lenses, 180° shutter motion blur. | `镜头：物理电影镜头。180°快门运动模糊。` |
| Skin | Pore-level realism: vellus hair, asymmetric moles, capillary flush, pore shadows matching the scene light. | `皮肤：毛孔级写实——汗毛、不对称痣、毛细血管潮红、毛孔阴影匹配现场光源。` |
| Physics | Real gravity and inertia, real weight, correct contact shadows, no floating props. | `物理：重力惯性真实——质量有真实重量、正确接触阴影。禁漂浮道具。` |
| Motion | Everyone in frame is moving from the first frame. | `每人从第一帧开始运动。` |
| Continuity | Characters, props and environment identical in every shot; no identity drift. | `连续性：角色、道具、环境每个镜头完全一致。禁身份漂移。` |
| Technical | Smooth motion; no shake except intended handheld breathing. | `技术：流畅运动。禁抖动（除手持呼吸感）。` |
| Audio | Ambient sound effects only; music and subtitles are added in post (unless the shot calls for them: [text-and-audio.md](text-and-audio.md)). | `音频：仅环境SFX。禁音乐。禁字幕。` |

Lighting, camera side, atmosphere and palette are **not** in the baseline: they are look decisions, so they come from the style prefix or from a preset the prefix names (§3). Performance comes from acting-director's paragraph in each prompt.

### Screens in frame
```
⚠️禁止屏幕/显示器向环境投射可见蓝色光芒——屏幕仅作为背景元素发光，不作为主光源。
⚠️禁止蓝色色溢（blue spill）打在人物皮肤和服装上。
```

### Wide shots and lenses 35mm or wider
```
禁光学畸变——禁桶形畸变、禁枕形畸变、禁鱼眼效果、禁广角变形，画面线条必须笔直，构图平整。
```

### Baseline forbid block (Chinese prompts, minus anything the prefix contradicts)
```
禁3D渲染。
禁游戏引擎、禁游戏CG过场质感。
禁光学畸变、禁桶形畸变、禁鱼眼。
禁漂浮道具。
禁身份漂移。
禁抖动（除手持呼吸感外）。
禁音乐。禁字幕。
```

## 3. Look presets (only when the style prefix chooses one)

A preset is a ready-made set of lines for a look decision. It is used **only** when the film's style prefix names it (e.g. "Lighting: practicals only"). Never apply a preset by default.

### Preset: practicals only (from Tan's earlier shotlists)

| Field | English | Chinese |
|---|---|---|
| Lighting | Only light sources that exist in the scene (windows, screens, lamps). No film fill light: no front fill, side fill, top or bottom light, reflectors, softboxes, LED strips or neon, nothing from off-frame. | `灯光：⚠️严格仅使用场景内实际存在的光源（practicals）——屏幕、显示器、窗户、实用吊灯/台灯等。禁止一切电影补光——禁正面光、禁侧面补光、禁顶光、禁底光、禁反光板、禁柔光箱、禁LED灯带、禁霓虹、禁任何画面外光源。` |
| Camera side | The camera shoots from the character's shadow side; practicals light the face's edge and the catchlights. | `摄影机始终在人物的阴影侧（shadow side）拍摄——面部自然受光但从较暗的一侧取景，practicals环境光照亮脸部轮廓和眼神光（catchlight）。` |
| Atmosphere | Light haze throughout for depth; no visible light beams. | `全程大气薄雾haze增加空气质感——禁止可见光束（god rays）。` |

Extra forbid lines for this preset:
```
禁正面光、禁侧面补光、禁反光板、禁柔光箱。
禁LED灯带、禁霓虹。
禁屏幕蓝光溢出。
禁可见光束（god rays）。
```

Lighting variants by scene type (this preset only):

| Scene | Chinese lighting line |
|---|---|
| Night interior, natural light only | `灯光：夜景——室内全部灯光关闭，禁任何室内光源（禁灯、禁台灯、禁屏幕光），整个空间唯一的光来自窗外城市夜景透过窗户洒入的冷蓝光。摄影机始终在人物的阴影侧拍摄。` |
| Interior with screens and practicals | `灯光：⚠️严格仅使用场景内实际存在的光源（practicals）——屏幕、工作站显示器、室内灯光。禁止一切电影补光。⚠️禁止屏幕/显示器向环境投射可见蓝色光芒——屏幕仅作为背景元素发光。主要照明来自室内暖白灯光和台灯的漫反射。摄影机始终在人物的阴影侧（shadow side）拍摄。⚠️禁止蓝色色溢（blue spill）打在人物皮肤和服装上。` |
| Day exterior | `灯光：仅自然日光——硬阳光+大气散射，摄影机始终在人物的阴影侧（shadow side）拍摄，contre-jour逆光从天空方向，禁反光板、禁补光、禁柔光箱。全程大气haze增加深度。` |
| Night exterior | `灯光：仅实际街灯、车头灯、店铺招牌反射、路灯。无任何摄影补光。摄影机在人物阴影侧。全程城市haze。` |
| Warm interior with lamps on | `灯光：仅室内实际灯光——温白色台灯、吊灯、暖色practicals。摄影机始终在阴影侧。无任何外部补光。haze轻微。` |

### Adding a preset

When a film's style prefix settles a look that's likely to recur (a lighting approach, a camera grammar), it can be saved here as a new preset with English and Chinese lines. Presets record decisions already made; they never stand in for the prefix.

Per-shot overrides (any look): say which lights are on, which are off (`禁` each forbidden source), the key light's direction, whether it's backlit (contre-jour) or side-lit, and any spill rules.

## 4. Headers and footer

| Where | Text |
|---|---|
| First line, continuous take | `单镜头（one-shot，无剪辑）。` |
| First line, internal cuts | `多机位剪辑（multi-shot）。` |
| Last line, always | `<duration>秒。<aspect ratio>。` e.g. `15秒。16:9。` |

The footer states the prompt's duration and aspect ratio. Use the prompt's actual duration (from the shot rows) and the aspect ratio from the style prefix's Technical line. Default 16:9; a film's style prefix can override it. A multi-shot prompt is still one envelope: the internal cuts add up to its duration.
