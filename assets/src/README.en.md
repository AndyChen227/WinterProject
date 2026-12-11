<p align="right"><a href="README.md"><img src="../deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.en.md) › [🎨 Artwork](../README.en.md) › 🖌️ Drawing scripts</sub>

# 🖌️ Drawing scripts

> Every illustration in the repo is an SVG drawn by these scripts, so the colors, lines, and the car all look the same. Python standard library only, nothing to install.
>
> Style: Google-like and minimal: white background, big rounded corners, soft color blocks, thin lines, only Google blue/red/yellow/green. Motion is sparse and smooth: the car blinks, four colored dots hop, and a small dot travels along each arrow in turn.
> Every picture is drawn twice: Chinese `xxx.svg` and English `xxx.en.svg`.

```bash
python3 assets/src/build.py          # redraw everything
python3 assets/src/build.py home     # redraw just one group
```

| File | What it draws | Where it goes |
| --- | --- | --- |
| `kit.py` | The brushes: palette, text, cards, arrows, the car and its faces | |
| `icons.py` | Small icons: mic, screen, chip… | |
| `levels.py` | Draws nothing: the eight levels' names, subtitles, and difficulty live here | |
| `en.py` | Draws nothing: the English for every Chinese phrase in the pictures | |
| `fig_home.py` | Banner, meet the car, roadmap ×11, repo map | `assets/home/` |
| `fig_plan.py` | The eight-level staircase, one card per level ×9 | `plan/img/` |
| `fig_docs.py` | The Guide's four diagrams, how to answer the hard questions, power diagram, Parts Check wiring diagram | `docs/img/`, `hardware/` |
| `fig_bom.py` | Shelf picture | `bom/img/` |
| `fig_journal.py` | Three steps a day | `journal/img/` |
| `fig_study.py` | Study path, note illustrations | `study/` |
| `fig_deco.py` | Each folder's cover, dividers, footers, the language switch | each folder's `img/`, `assets/deco/` |
| `fig_stickers.py` | Six stickers | `assets/stickers/` |
| `build.py` | Runs all of the above in one go | |

| Common edits | Where |
| --- | --- |
| Each level's name, subtitle, difficulty | `LEVELS` in `levels.py`; the roadmap, staircase, and cards all read it |
| Parts, new skill, and result on the cards | `CARDS` at the bottom of `fig_plan.py` |
| Pins on the Parts Check wiring diagram | `WIRES_MIC` / `WIRES_AMP` / `WIRES_LCD` in `fig_docs.py` |
| Which parts are on the shelf | `SHELVES` in `fig_bom.py` |
| Cover titles and taglines | `COVERS` in `fig_deco.py` |
| Palette | `PAL` at the top of `kit.py` |
| Changed Chinese text in a picture | Add the English in `en.py`; `build.py` lists anything missing |

<p align="center"><sub><a href="../README.en.md">← 🎨 Artwork</a> &nbsp;·&nbsp; <a href="../../README.en.md">🏠 Home</a></sub></p>
