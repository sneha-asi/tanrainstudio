# Chinese prompt patterns (提示词)

The structure of every Chinese Seedance prompt in the production shotlist. Hit every section in order; don't skip or reorder. Quoted dialogue stays in the spoken language (usually English: `"line"`).

Camera rules live in [camera-emotion.md](camera-emotion.md). The style section, lighting variants, headers and footer live in [style-block.md](style-block.md). Physical performance cues in Chinese live in acting-director ([`../../acting-director/references/physical-cues.md`](../../acting-director/references/physical-cues.md)). This file only says where each goes.

## Section order

| # | Section | Content |
|---|---|---|
| 0 | Header | `单镜头（one-shot，无剪辑）。` or `多机位剪辑（multi-shot）。` (see style-block.md) |
| 1 | Handle declarations | `@image1`, `@image2` … one line each |
| 2 | Universal warnings | `⚠️空间布局`, `⚠️对白规则`, `⚠️本视频严格只有N个镜头` |
| 3 | Shot blocks | `【镜头1】` `【镜头2】` …, or one single-shot block |
| 4 | Style | `风格：` the Chinese rendering of the style prefix + house defaults (style-block.md) |
| 5 | Background activity | `环境活动：` |
| 6 | Footer | `<duration>秒。<aspect ratio>。` (style-block.md) |

The style prefix sits in section 4, not at the very top. This is the position the Chinese structure was proven with in production; it's the one exception to "prefix first" (recorded in [`../../prompt-foundations/references/locked-text.md`](../../prompt-foundations/references/locked-text.md)).

## 1. Handle declarations

Every prompt declares its own handles. **Handles renumber per prompt**, not per scene: `@image1` is whatever this prompt's first reference is. The asset behind each handle is mapped by file name in the shotlist (never guessed).

```
@image1 (角色A) — [identity descriptors, Chinese rendering, verbatim]。[wardrobe 锁定短语, verbatim]。[current variable state: 湿发贴额 / 溅血渍 / 面部薄水雾 …]
@image2 (地点) — 三视图参考：上图=[view]，中图=[view]，下图=[view]。
@image3 (道具) — [object], [exact dimensions, e.g. 11cm×8.5cm], [verbatim text on the prop], [colour and material].
```

Rules:
- **Character handles** carry the locked identity descriptors and the wardrobe 锁定短语 head to toe, verbatim, plus props on the body. State changes between scenes (wet, dry, blood, dust) are written explicitly from the continuity sheet.
- **Location handles** describe the reference image's layout; for multi-view plates, say which view is which (`上图=`, `中图=`, `下图=`).
- **Prop handles** give exact dimensions where relevant, any text on the prop verbatim, colour and material.
- **Pose-only references** (body angle data, not to be rendered) carry an explicit warning:
  ```
  @image7 — ❌NOT A VIDEO FRAME❌ 此图仅用于提取@imageN的身体姿势角度数据。⚠️@image7是静态姿势参考——禁止将@image7渲染/复制/再现为视频的任何一帧。
  ```

## 2. Universal warnings

Declared at the top, before any shot block:

```
⚠️空间布局 / 人物位置：[see section 4 below]
⚠️对白规则：一句台词=一个镜头——每个角色的台词严格只出现在该角色的特写镜头内。
⚠️本视频严格只有N个镜头——禁止添加额外镜头。
```

The shot-count warning stops the model adding cuts of its own.

## 3. Shot blocks

Multi-shot prompts: one `【镜头N】` block per internal cut. Single-shot prompts: the same fields in one block, no `【镜头N】` header.

```
【镜头1】
机位：35mm广角，全景wide shot。⚠️持续时间⚠️严格约0.3-0.5秒（split-second flash establishing shot）。
背景：[location detail].
动作：[step by step].
⚠️0.3-0.5秒后⚠️立刻硬切（hard cut）到镜头2——无过渡、无淡出、无停留。

【镜头2】（紧接镜头1硬切而来）
机位：⚠️85mm长焦，⚠️F1.4极浅景深，⚠️@image1侧面紧凑特写。
摄影机运动：[from camera-emotion.md, matched to the focal character's emotion].
摄影机位置：[east / west / south / north of the character, relative to the main view].
背景：[detail, or 完全虚化为模糊色块和柔光斑 for tight close-ups].
动作：[step by step, numbered ① ② ③ when there's an arc].
⚠️⚠️⚠️微表演细节（actor performance micro-beats）：
- ① ...
- ② ...
```

Every shot block has:

| Field | Content | Source |
|---|---|---|
| 机位 | lens, aperture, shot size, handheld / static / dolly | camera-emotion.md |
| 摄影机运动 | camera move matched to emotion | camera-emotion.md |
| 摄影机位置 | where the camera stands, by compass direction | approved blocking |
| 背景 | what's behind, or "blurred to soft colour blocks" | location plate |
| 动作 | the action, numbered beats when there's an arc | script + shot row |
| 微表演细节 | the acting for this shot: objective-driven beats rendered as physical cues | acting-director (step 24) |

Name the cut type between blocks (`hard cut` / `dissolve`) and rule out the others. Timing per block comes from the shot rows (sized from `cue-sheet.csv`); the blocks add up to the prompt's duration.

## 4. Spatial blocking (空间布局)

Any prompt with two or more characters, or a key prop on a specific surface, mirrors the approved top-down schema ([`../../shotlist-builder/references/spatial-blocking.md`](../../shotlist-builder/references/spatial-blocking.md)). Never write this block from memory; work from the latest approved schema.

```
⚠️空间布局（MAIN VIEW=从[entrance]看向[far wall]，俯视图布局）：
位置A：@image4站在中央通道最前方靠近屏幕，面朝三人。
位置B：@image1和@image2在通道中间并肩站立，距@image4约3米，面朝@image4方向。
位置C：@image3站在@image1和@image2正后方1.5米处——不在他们旁边，严格在他们背后，被他们的身体部分遮挡——也面朝@image4方向。
⚠️@image1左肩与@image2右肩间距约40厘米。@image3的头顶高度严格低于@image1和@image2的肩部连线（站位较远造成的视觉缩小）。
```

Always include: distances in meters, compass directions relative to the declared main view, who occludes whom, which way each character faces, and any heights or eyelines the model might get wrong.

## 5. Dialogue rules

**Base rule** (in the universal warnings): one line = one shot; a character's line appears only in their own close-up.

**Line addressing**: every line states whom it's aimed at:
```
严格朝向 [角色X] 说（视线、声音方向都明确指向 [角色X]，不是对其他人说的）。
```

**Interruption**: when A is cut off mid-word by B:
```
⚠️例外（对白打断）：第N镜头中[A]说"[start of A's line]——[word at break]"⚠️被第N+1镜头中[B]的台词强行打断——硬切发生在[A]说"[word]"中间，[A]的声音被[B]的台词覆盖切断。⚠️这是有意的对白打断（interruption），制造紧张冲突感。
```
Then in shot N+1: `镜头第一帧时[B]通过鼻孔大幅度急吸气（sharp inhale）——抓取空气准备打断。`

**Lines from bokeh**: a blurred character may speak, but the silhouette must match: head angled toward the listener, the breath before the words readable even through blur.

**Voice**: when a character speaks, the Chinese rendering of their locked voice prompt (acting-director) goes in with the line, verbatim. Silent characters get none.

## 6. Background activity (环境活动)

Populated locations never have empty backgrounds. Describe what the extras are doing:

```
环境活动（匹配@image6）：⚠️背景必须充满大量活动的工作人员——禁止空旷背景。多名分析员在工作站旁快速打字、站起交接文件、弯腰核对屏幕数据、两人并排讨论。多人在通道和工作台之间来回走动。
```

Quiet locations still describe the stillness: what isn't moving, what kind of silence.

```
完全寂静——禁背景音乐、禁画外人声。仅环境SFX：远处城市低频嗡鸣、暖气管道轻响、湿靴踩在木地板上的回响。
```

## 7. Failure-mode warnings (⚠️)

Anticipate what the model will get wrong and pre-empt it. `⚠️` = important; `⚠️⚠️⚠️` = critical (handle contamination, identity drift, light spill, prop misplacement, focus drift on inserts).

Mark with `⚠️`: every distance, every object position, every prohibition, key blocking, eyeline locks, the timing of any line or action, and any exception to a general rule.

**Negative phrasing in Chinese prompts.** This structure uses explicit `禁…` lines; they were proven in production for this model. Where a positive form exists, state it first and keep the `禁` line as reinforcement (e.g. `严格仅使用场景内实际存在的光源` before `禁补光`). The general rule is in [`../../prompt-foundations/references/universal-rules.md`](../../prompt-foundations/references/universal-rules.md).

The standard forbid block and lighting rules are in [style-block.md](style-block.md). Common failure modes and their counters:

| Failure | Counter |
|---|---|
| Handle contamination (one character wears another's clothes) | Restate each character's full wardrobe 锁定短语 in their handle. |
| Identity drift across cuts | `连续性：角色、道具、环境每个镜头完全一致。禁身份漂移。` |
| Pose reference rendered as a frame | `❌NOT A VIDEO FRAME❌` handle warning |
| Light spill on skin | `禁止蓝色色溢打在人物皮肤和服装上` |
| Wide-angle distortion | `禁光学畸变——禁桶形畸变、禁枕形畸变、禁鱼眼效果、禁广角变形` |
| Floating props | `禁漂浮道具` |
| God rays | `禁止可见光束（god rays）` |
| Empty background | Background activity callout (section 6) |
| Hand chaos | For hand close-ups, state the finger count and the exact action. |
| Scale mismatch | Restate heights for multi-character shots. |
| Camera going wild in handheld | `禁稳定器` plus `画面带有机呼吸感微晃` |
| Extra cuts | `⚠️本视频严格只有N个镜头——禁止添加额外镜头` |
| Focus drift on inserts | `⚠️焦平面严格锁定在 [object]——绝对禁止焦点漂移、绝对禁止 rack focus、绝对禁止 autofocus 跳变` |

**Rule replacement**: when a new rule contradicts an earlier one, the new one wins, and you say so explicitly:
```
⚠️替换规则：原规则[X]替换为新规则[Y]——[reason if not obvious]。
```

## 8. Length

Prompts run from ~150 characters (simple inserts) to 2000+ (reaction shots with a seven-beat arc). The long ones are long because micromanaging the performance is what makes them work; don't trim them to look neat. Stay under the practical limit in [`../../shotlist-builder/references/prompt-density.md`](../../shotlist-builder/references/prompt-density.md) (~2500 characters).

## 9. Voice of the prompt

Write blocking notes, not AI-video prose. Not "a beautiful shot of…", but "角色A距冰箱2米，背对镜头，重心在左脚，右手仍将照片握在大腿高度".
