<!-- assets/characters/src/recipes/ — Recipes: the JSON files that say how each expression looks and moves -->

<p align="right"><a href="README.md"><img src="../../../deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../../../../README.zh.md) › [🎨 图库](../../../README.zh.md) › [🎭 屏幕上的角色](../../README.zh.md) › [🖌️ 角色图的脚本](../README.zh.md) › 🧾 配方</sub>

# 🧾 配方

> 脚本只管「怎么画」，「画成什么样」都写在这五个 JSON 里。想改一个表情，改这里，再重新跑[脚本](../README.zh.md)。

| 文件 | 管什么 | 谁来读 |
| --- | --- | --- |
| `expressions.json` | 24 个表情的定稿：脸（眼睛、眉毛、嘴）、背景的两个渐变色、小符号 | `faces.py`、`compose*.py` |
| `face-variants.json` | 动画里要换的 70 张脸：睁眼、半睁、闭眼、几种口型 | `faces.py` |
| `animations.json` | 24 段动画：多少帧、每一帧用哪张脸、给 Unity 那一步的动作说明 | `compose_all.py`、Unity 那一步 |
| `symbols-still.json` | 静态图里小符号放在哪、多大 | `compose.py` |
| `symbols-anim.json` | 动画里小符号放在哪、多大，怎么跟着动作变大变亮 | `compose_anim.py` |

## 🔍 一条配方长什么样

`expressions.json` 里的第 19 个表情「掉眼泪」：

```json
{"n": 19, "id": "cry", "zh": "掉眼泪",
 "face": {"eye": 2, "brow": "sad", "dy": 10, "mouth": 9, "blush": 0.25, "tears": ["stream", [[60, 101], [196, 101]]]},
 "bg": ["#DFE4EC", "#BCC7D8"]}
```

| 字段 | 意思 |
| --- | --- |
| `n`、`id`、`zh` | 编号、英文名、中文名。文件名就是 `编号-英文名` |
| `face.eye` | 用第几套眼睛，1–12（见下表） |
| `face.brow` | 眉毛：`own` 用这套眼睛自带的，`sad` 八字眉，`quirk` 一高一低；不写就是普通的 |
| `face.dy` | 眉毛上下挪几个像素，正数往下 |
| `face.mouth` | 用第几种嘴，1–9（见下表） |
| `face.ms`、`face.rot` | 嘴的大小（1 是原样）、嘴歪几度 |
| `face.blush` | 脸红的深浅，0–1 |
| `face.tears` | 眼泪：`drop` 一滴，`stream` 一道，后面是左右眼的位置 |
| `face.gaze`、`face.tiny` | 眼珠往哪看；`tiny` 是吓到时缩小的瞳孔 |
| `face.lids` | 只在 `face-variants.json` 里：眨眼时换成另一套眼睛的眼皮 |
| `bg` | 背景渐变的两个颜色，从上到下 |
| `sym` | 小符号：`bars` 音量条、`dots` 四色小点、`zzz`、`spark` 闪电、`bang` 感叹号、`shock`「!?」、`question` 问号、`sweat` 汗滴、`heart` 爱心 |

| 眼睛 | | 嘴 | |
| :-: | --- | :-: | --- |
| 1 | 平常 | 1 | 一字嘴 |
| 2 | 半睁 | 2 | 微笑 |
| 3 | 闭眼 | 3 | 微微下撇 |
| 4 | 平常，略大 | 4 | 小张嘴 |
| 5 | 生气 | 5 | 中张嘴 |
| 6 | 生气，半睁 | 6 | 大张嘴 |
| 7 | 皱眉闭眼 | 7 | 咬牙 |
| 8 | 瞪大，瞳孔缩小 | 8 | 大笑 |
| 9 | 用力闭眼 | 9 | 撇嘴 |
| 10 | 眨单眼 | | |
| 11 | 凌厉 | | |
| 12 | 认真 | | |

## 🎞️ 动画的配方

| 在哪 | 字段 | 意思 |
| --- | --- | --- |
| `animations.json` | `fps`、`frame_size`、`sheet_columns` | 每秒 12 帧；渲染时一帧 480×640（屏幕的两倍），一行排 8 帧 |
| | `common_motion` | 每一段都有的底层动作：呼吸、头的微动、头发跟着晃 |
| | `items[].frames` | 这一段有多少帧 |
| | `items[].face_track` | 每一帧用哪张脸，名字对应 `face-variants.json` 里的 `file` |
| | `items[].pose`、`items[].motion` | 给 Unity 那一步的姿势和动作说明，是当时的原话 |
| `symbols-anim.json` | `x`、`y`、`u` | 小符号的位置和大小，按画面宽高的比例 |
| | `env` | 闪电怎么跟着动作变：`[第几帧, 大小, 亮度]` |
| | `flash` | 哪一帧背景亮一下，和亮的程度 |

<img src="../../../deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🖌️ 角色图的脚本</a> &nbsp;·&nbsp; <a href="../../README.zh.md">🎭 屏幕上的角色</a></sub></p>
