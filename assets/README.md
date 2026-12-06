<sub>[🏠 首页](../README.md) › 🎨 图库</sub>

<img src="img/cover.svg" alt="图库 assets/：贴纸、插图和画它们的脚本" width="100%">

| | 这里放什么 | 在哪 |
| :-: | --- | --- |
| 🏠 | 首页用的图：横幅、认识小车、路线图、仓库地图 | [`home/`](home) |
| 🐱 | 六张小车贴纸 | [`stickers/`](stickers) |
| 〰️ | 分隔线和页脚 | [`deco/`](deco) |
| 🎭 | 角色：看板娘小橙、同人图 | [`characters/`](characters) |
| 🖌️ | 画这些图的脚本 | [`src/`](src) |

<sub>只有一页用的图不放这里，放在那一页旁边的 <code>img/</code> 里：比如每个文件夹的封面、图解的四张图、采购清单的货架图。</sub>

## 🐱 贴纸

| <img src="stickers/hi.svg" width="110"> | <img src="stickers/go.svg" width="110"> | <img src="stickers/done.svg" width="110"> | <img src="stickers/think.svg" width="110"> | <img src="stickers/buy.svg" width="110"> | <img src="stickers/oops.svg" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| `hi` | `go` | `done` | `think` | `buy` | `oops` |

```html
<img src="assets/stickers/done.svg" alt="搞定啦" width="120" align="right">
```

## 🎭 角色

| <a href="characters/cora"><img src="characters/cora/cora.svg" height="150" alt="小橙 Cora"></a> | <a href="characters/fanart"><img src="characters/fanart/tsundere-railgun-by-eudetenis.jpg" height="150" alt="御坂美琴同人图 Tsundere Railgun，作者 EUDETENIS"></a> |
| :-: | :-: |
| [小橙 Cora](characters/cora)<br><sub>原创的屏幕看板娘</sub> | [同人图](characters/fanart)<br><sub>别人的作品，CC BY-NC-ND 3.0，只能原样放</sub> |

## ➕ 想加新图

| 想要 | 怎么做 |
| --- | --- |
| 改一张图上的字或颜色 | 改 [`src/`](src) 里对应的脚本，运行 `python3 assets/src/build.py` |
| 加一张同样风格的新图 | 在 `src/` 里照着写一个函数，用同一套配色和小车 |
| 放自己拍的照片 | 放在用到它的那一页旁边的 `img/` 里，不放这里 |

<img src="deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="src">🖌️ 画图脚本 →</a></sub></p>
