<p align="right"><a href="README.md"><img src="../deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🎨 图库](../README.zh.md) › 🖌️ 画图脚本</sub>

# 🖌️ 画图脚本

> 仓库里的插图都是这些脚本画出来的 SVG，所以颜色、线条、小车长得一样。只用 Python 标准库，不用装东西。
>
> 风格：Google 式简约——白底、大圆角、浅色块、细线，只用谷歌蓝红黄绿；动画少而顺：小车眨眼、四色小点跳、小圆点沿箭头依次跑过去。
> 每张图画两遍：中文版 `xxx.svg`，英文版 `xxx.en.svg`。

```bash
python3 assets/src/build.py          # 全部重画
python3 assets/src/build.py home     # 只重画某一组
```

| 文件 | 画什么 | 画到哪 |
| --- | --- | --- |
| `kit.py` | 画笔：配色、文字、卡片、箭头、小车和它的表情 | |
| `icons.py` | 小图标：麦克风、屏幕、芯片…… | |
| `levels.py` | 不画图：八关的名字、小字、难度都写在这里 | |
| `en.py` | 不画图：图里每一句中文对应的英文 | |
| `fig_home.py` | 横幅、认识小车、路线图 ×11、仓库地图 | `assets/home/` |
| `fig_plan.py` | 八关的台阶图、每一关的卡片 ×9 | `plan/img/` |
| `fig_docs.py` | 图解的四张图、难题怎么答、供电图、验货接线图 | `docs/img/`、`hardware/` |
| `fig_bom.py` | 货架图 | `bom/img/` |
| `fig_journal.py` | 每天三步 | `journal/img/` |
| `fig_study.py` | 学习路线、笔记配图 | `study/` |
| `fig_deco.py` | 每个文件夹的封面、分隔线、页脚、中英切换按钮 | 各文件夹的 `img/`、`assets/deco/` |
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
| 图里的中文改了 | `en.py` 里补上英文；漏了的话 `build.py` 跑完会列出来 |

<p align="center"><sub><a href="../README.zh.md">← 🎨 图库</a> &nbsp;·&nbsp; <a href="../../README.zh.md">🏠 首页</a></sub></p>
