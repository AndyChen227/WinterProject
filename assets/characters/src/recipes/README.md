<!-- assets/characters/src/recipes/ — Recipes: the JSON files that say how each expression looks and moves -->

<p align="right"><a href="README.zh.md"><img src="../../../deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../../../README.md) › [🎨 Artwork](../../../README.md) › [🎭 On-screen character](../../README.md) › [🖌️ Character scripts](../README.md) › 🧾 Recipes</sub>

# 🧾 Recipes

> The scripts only know how to draw. What gets drawn is written in these five JSON files. To change an expression, change it here and run the [scripts](../README.md) again.

| File | What it holds | Read by |
| --- | --- | --- |
| `expressions.json` | The 24 final expressions: face (eyes, brows, mouth), the two background gradient colors, the symbol | `faces.py`, `compose*.py` |
| `face-variants.json` | The 70 faces swapped in during animations: eyes open, half open, shut, and several mouth shapes | `faces.py` |
| `animations.json` | The 24 animations: number of frames, which face each frame uses, and the motion notes for the Unity step | `compose_all.py`, the Unity step |
| `symbols-still.json` | Where the symbol sits in a still, and how big | `compose.py` |
| `symbols-anim.json` | Where the symbol sits in an animation, how big, and how it swells and brightens with the action | `compose_anim.py` |

## 🔍 What one recipe looks like

Expression 19, Tears, in `expressions.json`:

```json
{"n": 19, "id": "cry", "zh": "掉眼泪",
 "face": {"eye": 2, "brow": "sad", "dy": 10, "mouth": 9, "blush": 0.25, "tears": ["stream", [[60, 101], [196, 101]]]},
 "bg": ["#DFE4EC", "#BCC7D8"]}
```

| Field | Meaning |
| --- | --- |
| `n`, `id`, `zh` | Number, English name, Chinese name. The file name is `number-name` |
| `face.eye` | Which eye set, 1–12 (see the table below) |
| `face.brow` | Brows: `own` keeps the ones that come with the eye set, `sad` slopes them down, `quirk` sets one high and one low; leave it out for normal brows |
| `face.dy` | Moves the brows by this many pixels; positive is down |
| `face.mouth` | Which mouth, 1–9 (see the table below) |
| `face.ms`, `face.rot` | Mouth size (1 is unchanged) and mouth tilt in degrees |
| `face.blush` | How strong the blush is, 0–1 |
| `face.tears` | Tears: `drop` is one drop, `stream` a streak, followed by the positions under each eye |
| `face.gaze`, `face.tiny` | Where the irises look; `tiny` gives the shrunken pupils of a fright |
| `face.lids` | Only in `face-variants.json`: for a blink, swap in the eyelids of another eye set |
| `bg` | The two background gradient colors, top to bottom |
| `sym` | The symbol: `bars` sound bars, `dots` four hopping dots, `zzz`, `spark` sparks, `bang` exclamation mark, `shock` "!?", `question` question mark, `sweat` sweat drop, `heart` hearts |

| Eyes | | Mouth | |
| :-: | --- | :-: | --- |
| 1 | Normal | 1 | Straight line |
| 2 | Half open | 2 | Smile |
| 3 | Closed | 3 | Slightly turned down |
| 4 | Normal, a little bigger | 4 | Slightly open |
| 5 | Angry | 5 | Half open |
| 6 | Angry, half open | 6 | Wide open |
| 7 | Frowning, closed | 7 | Gritted teeth |
| 8 | Wide, pupils shrunk | 8 | Big laugh |
| 9 | Squeezed shut | 9 | Pout |
| 10 | One eye winking | | |
| 11 | Piercing | | |
| 12 | Serious | | |

## 🎞️ Animation recipes

| Where | Field | Meaning |
| --- | --- | --- |
| `animations.json` | `fps`, `frame_size`, `sheet_columns` | 12 frames per second; each frame is rendered at 480×640 (twice the screen), 8 frames per row |
| | `common_motion` | The base motion every animation has: breathing, small head movement, hair that follows |
| | `items[].frames` | How many frames this animation has |
| | `items[].face_track` | Which face each frame uses; the names match `file` in `face-variants.json` |
| | `items[].pose`, `items[].motion` | Pose and motion notes for the Unity step, in the original wording (Chinese) |
| `symbols-anim.json` | `x`, `y`, `u` | Symbol position and size, as fractions of the frame's width and height |
| | `env` | How the sparks follow the action: `[frame, size, brightness]` |
| | `flash` | Which frames briefly brighten the background, and by how much |

<img src="../../../deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🖌️ Character scripts</a> &nbsp;·&nbsp; <a href="../../README.md">🎭 On-screen character</a></sub></p>
