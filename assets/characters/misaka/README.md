<!-- assets/characters/misaka/ — Misaka Mikoto: character card, all 24 expressions, source and license -->

<p align="right"><a href="README.zh.md"><img src="../../deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../../README.md) › [🎨 Artwork](../../README.md) › [🎭 On-screen character](../README.md) › ⚡ Misaka Mikoto</sub>

# ⚡ Misaka Mikoto

<div align="center">

| <img src="anim/01-idle.gif" alt="Idle" width="160"> | <img src="anim/24-railgun.gif" alt="Railgun" width="160"> | <img src="anim/19-cry.gif" alt="Tears" width="160"> |
| :-: | :-: | :-: |
| Cool | Sharp | With a vulnerable side |

</div>

> Cool, sharp, a big-sister type. Cool on the surface, with a vulnerable side. Never cutesy, never over the top.

| | |
| --- | --- |
| 📖 From | *A Certain Scientific Railgun* |
| 👔 Outfit | Winter school uniform: blazer and red bow |
| 📱 Framing | Portrait 240×320, waist up |
| 😊 Expressions | 24, each with one [still](still/README.md) and one [animation](anim/README.md) |
| 🏷️ File names | `number-name`, e.g. `05-happy.png` and `05-happy.gif` |

<a id="expressions"></a>

## 🎬 The 24 expressions

<sub>Sorted into five groups by use. This is only how the artwork is organized; which car state shows which expression gets decided in [Level 2](../../../plan/2-face.md).</sub>

**💬 The four conversation states**

| <img src="anim/01-idle.gif" alt="Idle" width="110"> | <img src="anim/02-listen.gif" alt="Listening" width="110"> | <img src="anim/03-think.gif" alt="Thinking" width="110"> | <img src="anim/04-talk.gif" alt="Talking" width="110"> |
| :-: | :-: | :-: | :-: |
| 01 Idle | 02 Listening | 03 Thinking | 04 Talking |

**😊 Good moods**

| <img src="anim/05-happy.gif" alt="Happy" width="110"> | <img src="anim/09-gentle.gif" alt="Gentle smile" width="110"> | <img src="anim/10-wink.gif" alt="Wink" width="110"> | <img src="anim/13-smug.gif" alt="Smug" width="110"> | <img src="anim/17-shy.gif" alt="Shy" width="110"> | <img src="anim/23-love.gif" alt="Love" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 05 Happy | 09 Gentle smile | 10 Wink | 13 Smug | 17 Shy | 23 Love |

**😞 Bad moods**

| <img src="anim/06-sad.gif" alt="Sad" width="110"> | <img src="anim/08-angry.gif" alt="Angry" width="110"> | <img src="anim/15-speechless.gif" alt="Speechless" width="110"> | <img src="anim/16-hmph.gif" alt="Hmph" width="110"> | <img src="anim/18-pout.gif" alt="Pout" width="110"> | <img src="anim/19-cry.gif" alt="Tears" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 06 Sad | 08 Angry | 15 Speechless | 16 Hmph | 18 Pout | 19 Tears |

**❗ Reactions**

| <img src="anim/11-surprised.gif" alt="Surprised" width="110"> | <img src="anim/12-startled.gif" alt="Startled" width="110"> | <img src="anim/14-serious.gif" alt="Serious" width="110"> | <img src="anim/21-puzzled.gif" alt="Puzzled" width="110"> |
| :-: | :-: | :-: | :-: |
| 11 Surprised | 12 Startled | 14 Serious | 21 Puzzled |

**💪 Tired, or going all out**

| <img src="anim/07-sleepy.gif" alt="Sleepy" width="110"> | <img src="anim/22-yawn.gif" alt="Yawn" width="110"> | <img src="anim/20-effort.gif" alt="Straining" width="110"> | <img src="anim/24-railgun.gif" alt="Railgun" width="110"> |
| :-: | :-: | :-: | :-: |
| 07 Sleepy | 22 Yawn | 20 Straining | 24 Railgun |

<a id="credits"></a>

## 📜 Source and license

| | Source | How it may be used |
| :-: | --- | --- |
| 🎭 Character | Misaka Mikoto, from *A Certain Scientific Railgun* (original story by Kazuma Kamachi, manga by Motoi Fuyukawa) | Copyright belongs to the original creators and rights holders. This is a fan render, used only in this learning project, non-commercial |
| 🧍 3D model | A model published online by its author. Author name and link: to be added | The author's terms: no commercial use; personal use is fine. The model files and textures are not in this repository |
| 🎨 Shader | A toon shader package used in Unity | Source and license not verified; not in this repository |
| ✏️ Expressions, motion, backgrounds, symbols | Made for this project: Chan set the direction and gave feedback, the AI assistant Claude did the work | Same as above, non-commercial |

<sub>If you are the model's author or a rights holder and feel this use is not appropriate, please open an issue to let me know.</sub>

## 🛠️ How it was made

| Step | What happens | Where |
| :-: | --- | --- |
| ①&nbsp;Swap&nbsp;the&nbsp;face | This model's face cannot move, so every expression is a different face texture: pick one of 12 eye sets and one of 9 mouths, then draw brows, blush and tears on top | [`src/faces.py`](../src/README.md) |
| ②&nbsp;Pose | Pose and animate the model in Unity, rendered at 12 frames per second as images with a transparent background | On Chan's computer, not in this repository |
| ③&nbsp;Compose | Add a gradient background and moving symbols, shrink to screen size, save as PNG and GIF | [`src/compose*.py`](../src/README.md) |

<sub>Exactly which eyes, mouth, background and motion each expression uses is written down in the [recipes](../src/recipes/README.md).</sub>

<img src="../../deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🎭 On-screen character</a> &nbsp;·&nbsp; <a href="still/README.md">🖼️ Stills</a> &nbsp;·&nbsp; <a href="anim/README.md">🎬 Animations</a> &nbsp;·&nbsp; <a href="../src/README.md">🖌️ Scripts →</a></sub></p>
