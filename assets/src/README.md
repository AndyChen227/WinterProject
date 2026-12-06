<sub>[🏠 首页](../../README.md) › [🎨 图库](../README.md) › 🖌️ 画图脚本</sub>

# 🖌️ 画图脚本

> 仓库里的插图都是这些脚本画出来的 SVG，所以颜色、线条、小车长得一样。只用 Python 标准库，不用装东西。

```bash
python3 assets/src/build.py          # 全部重画
python3 assets/src/build.py home     # 只重画某一组
```

| 文件 | 画什么 | 画到哪 |
| --- | --- | --- |
| `kit.py` | 画笔：配色、文字、卡片、箭头、小车和它的表情 | |
| `icons.py` | 小图标：麦克风、屏幕、芯片…… | |
| `levels.py` | 不画图：八关的名字、小字、难度都写在这里 | |
| `fig_home.py` | 横幅、认识小车、路线图 ×11、仓库地图 | `assets/home/` |
| `fig_plan.py` | 八关的台阶图、每一关的卡片 ×9 | `plan/img/` |
| `fig_docs.py` | 图解的四张图、难题怎么答、供电图、验货接线图 | `docs/img/`、`hardware/` |
| `fig_bom.py` | 货架图 | `bom/img/` |
| `fig_journal.py` | 每天三步 | `journal/img/` |
| `fig_study.py` | 学习路线、笔记配图 | `study/` |
| `fig_deco.py` | 每个文件夹的封面、分隔线、页脚 | 各文件夹的 `img/`、`assets/deco/` |
| `fig_stickers.py` | 六张贴纸 | `assets/stickers/` |
| `build.py` | 一键运行上面所有脚本 | |

| 常改的地方 | 在哪 |
| --- | --- |
| 每一关的名字、小字、难度 | `levels.py` 里的 `LEVELS`，路线图、台阶图、卡片都读它 |
| 卡片上的零件、新知识、成果 | `fig_plan.py` 最下面的 `CARDS` |
| 验货接线图的引脚 | `fig_docs.py` 里的 `WIRES_MIC` / `WIRES_AMP` / `WIRES_LCD` |
| 货架上有哪些元件 | `fig_bom.py` 里的 `SHELVES` |
| 封面上的标题和一句话 | `fig_deco.py` 里的 `COVERS` |
| 配色 | `kit.py` 最上面的 `PAL` |

<p align="center"><sub><a href="../README.md">← 🎨 图库</a> &nbsp;·&nbsp; <a href="../../README.md">🏠 首页</a></sub></p>
