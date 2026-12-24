<!-- assets/characters/src/ — Scripts that bake the face textures and compose the stills and animations -->

<p align="right"><a href="README.zh.md"><img src="../../deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../../README.md) › [🎨 Artwork](../../README.md) › [🎭 On-screen character](../README.md) › 🖌️ Character scripts</sub>

# 🖌️ Character scripts

> The character artwork is made in three steps. The scripts here cover steps ① and ③; step ② happens in Unity and is not in this repository.

| Step | What happens | Script | Also needs |
| :-: | --- | --- | --- |
| ①&nbsp;Swap&nbsp;the&nbsp;face | Pick eyes and a mouth from the model's face texture, draw brows, blush and tears, and save one face per expression | `faces.py` | The model's face texture (not in this repository) |
| ②&nbsp;Pose | Pose and animate the model in Unity, rendering each frame with a transparent background | Not in this repository | The model and the shader |
| ③&nbsp;Compose | Add a gradient background and symbols, shrink to 240×320, save as PNG and GIF | `compose.py`, `compose_all.py` | The images rendered in step ② |

## 📄 What each file does

| File | What it does |
| --- | --- |
| `faces.py` | Step ①. Builds every face from its recipe: the expression faces, plus the faces swapped in for blinking and talking during animations |
| `symbols.py` | The background gradients and the small symbols (sparks, question mark, Zzz, hearts…), shared by stills and animations |
| `compose.py` | Step ③, stills: background + character + symbol; writes 24 images and one overview sheet |
| `compose_anim.py` | Step ③, one animation: the symbol moves along with the action; writes a GIF and single frames |
| `compose_all.py` | Step ③, all animations: runs `compose_anim.py` for each of the 24 expressions, then builds an overview |
| [`recipes/`](recipes/README.md) | Recipes: the JSON files these scripts read |

## ▶️ How to run

```bash
cd assets/characters/src

# ① faces: 24 for the expressions, 70 swapped in during animations
python3 faces.py <face_texture.png> <output_folder> recipes/expressions.json
python3 faces.py <face_texture.png> <output_folder> recipes/face-variants.json

# ③ stills
python3 compose.py <renders_folder> recipes/expressions.json <output_folder> recipes/symbols-still.json

# ③ all animations
python3 compose_all.py <frame_sheets_folder> recipes/animations.json recipes/expressions.json recipes/symbols-anim.json <output_folder>
```

| Good to know | |
| --- | --- |
| Requirements | Python 3, Pillow, numpy; `compose_all.py` also needs ffmpeg for the overview video |
| Fonts | The paths are at the top of `symbols.py` and are Linux paths; change them on another system |
| Not runnable from the repository alone | The model's face texture and the Unity renders are missing; neither is in this repository (see the [character card](../misaka/README.md#credits) for why) |
| Output file names | The scripts write names like `05_happy_240.png`; in the repository they were renamed to `05-happy.png` |
| Verified? | On 2026-12-24 everything was rebuilt with these scripts and recipes: the 70 animation faces, the 24 stills and the 24 animations were compared with the final artwork frame by frame and are identical |

<img src="../../deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🎭 On-screen character</a> &nbsp;·&nbsp; <a href="recipes/README.md">🧾 Recipes →</a></sub></p>
