<!-- assets/ — Shared artwork and the scripts that draw it -->

<p align="right"><a href="README.zh.md"><img src="deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › 🎨 Artwork</sub>

<img src="img/cover.en.svg" alt="Artwork assets/: stickers, illustrations, and the scripts that draw them" width="100%">

| | What goes here | Where |
| :-: | --- | --- |
| 🏠 | Home page images: banner, meet the car, roadmap, repo map | [`home/`](home) |
| 🐱 | Six car stickers | [`stickers/`](stickers) |
| 🎭 | The on-screen character: 24 expressions as stills and animations | [`characters/`](characters/README.md) |
| 〰️ | Dividers, footers, the language switch | [`deco/`](deco) |
| 🖌️ | Scripts that draw all of these | [`src/`](src/README.md) |

<sub>Images used on only one page don't go here; they go in the <code>img/</code> next to that page: e.g. each folder's cover, the Guide's four diagrams, the parts list's shelf picture.</sub>

## 🎭 The on-screen character

<p align="center">
<a href="characters/README.md"><img src="characters/misaka/anim/01-idle.gif" alt="Idle" width="110"><img src="characters/misaka/anim/02-listen.gif" alt="Listening" width="110"><img src="characters/misaka/anim/03-think.gif" alt="Thinking" width="110"><img src="characters/misaka/anim/04-talk.gif" alt="Talking" width="110"></a>
</p>

<p align="center"><sub>Idle · Listening · Thinking · Talking ｜ 24 expressions in all, in <a href="characters/README.md"><code>characters/</code></a></sub></p>

## 🐱 Stickers

| <img src="stickers/hi.en.svg" width="110"> | <img src="stickers/go.en.svg" width="110"> | <img src="stickers/done.en.svg" width="110"> | <img src="stickers/think.en.svg" width="110"> | <img src="stickers/buy.en.svg" width="110"> | <img src="stickers/oops.en.svg" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| `hi` | `go` | `done` | `think` | `buy` | `oops` |

```html
<img src="assets/stickers/done.svg" alt="Done!" width="120" align="right">
```

## ➕ Adding new artwork

| I want to | How |
| --- | --- |
| Change the text or colors on an image | Edit the matching script in [`src/`](src/README.md), then run `python3 assets/src/build.py` |
| Add a new image in the same style | Write a new function in `src/` following the others, using the same palette and car |
| Add my own photos | Put them in the `img/` next to the page that uses them, not here |
| Add expressions to the on-screen character, or a new character | Put them in [`characters/`](characters/README.md): final artwork only, with source and license noted on the character card |

<img src="deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="src/README.md">🖌️ Drawing scripts →</a></sub></p>
