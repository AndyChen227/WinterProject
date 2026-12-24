<!-- assets/ — Shared artwork and the scripts that draw it -->

<p align="right"><a href="README.md"><img src="deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › 🎨 图库</sub>

<img src="img/cover.svg" alt="图库 assets/：贴纸、插图和画它们的脚本" width="100%">

| | 这里放什么 | 在哪 |
| :-: | --- | --- |
| 🏠 | 首页用的图：横幅、认识小车、路线图、仓库地图 | [`home/`](home) |
| 🐱 | 六张小车贴纸 | [`stickers/`](stickers) |
| 🎭 | 屏幕上的角色：24 个表情的静态图和动图 | [`characters/`](characters/README.zh.md) |
| 〰️ | 分隔线、页脚、中英切换按钮 | [`deco/`](deco) |
| 🖌️ | 画这些图的脚本 | [`src/`](src/README.zh.md) |

<sub>只有一页用的图不放这里，放在那一页旁边的 <code>img/</code> 里：比如每个文件夹的封面、图解的四张图、采购清单的货架图。</sub>

## 🎭 屏幕上的角色

<p align="center">
<a href="characters/README.zh.md"><img src="characters/misaka/anim/01-idle.gif" alt="待机" width="110"><img src="characters/misaka/anim/02-listen.gif" alt="听" width="110"><img src="characters/misaka/anim/03-think.gif" alt="想" width="110"><img src="characters/misaka/anim/04-talk.gif" alt="说" width="110"></a>
</p>

<p align="center"><sub>待机 · 听 · 想 · 说 ｜ 一共 24 个表情，都在 <a href="characters/README.zh.md"><code>characters/</code></a></sub></p>

## 🐱 贴纸

| <img src="stickers/hi.svg" width="110"> | <img src="stickers/go.svg" width="110"> | <img src="stickers/done.svg" width="110"> | <img src="stickers/think.svg" width="110"> | <img src="stickers/buy.svg" width="110"> | <img src="stickers/oops.svg" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| `hi` | `go` | `done` | `think` | `buy` | `oops` |

```html
<img src="assets/stickers/done.svg" alt="搞定啦" width="120" align="right">
```

## ➕ 想加新图

| 想要 | 怎么做 |
| --- | --- |
| 改一张图上的字或颜色 | 改 [`src/`](src/README.zh.md) 里对应的脚本，运行 `python3 assets/src/build.py` |
| 加一张同样风格的新图 | 在 `src/` 里照着写一个函数，用同一套配色和小车 |
| 放自己拍的照片 | 放在用到它的那一页旁边的 `img/` 里，不放这里 |
| 给屏幕上的角色加表情、换角色 | 放 [`characters/`](characters/README.zh.md)：只放定稿，来源和授权记在角色卡里 |

<img src="deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="src/README.zh.md">🖌️ 画图脚本 →</a></sub></p>
