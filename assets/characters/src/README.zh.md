<!-- assets/characters/src/ — Scripts that bake the face textures and compose the stills and animations -->

<p align="right"><a href="README.md"><img src="../../deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../../../README.zh.md) › [🎨 图库](../../README.zh.md) › [🎭 屏幕上的角色](../README.zh.md) › 🖌️ 角色图的脚本</sub>

# 🖌️ 角色图的脚本

> 角色的图分三步做出来。这里的脚本管第 ① 步和第 ③ 步；第 ② 步在 Unity 里做，不在仓库里。

| 步骤 | 做什么 | 用哪个脚本 | 还需要 |
| :-: | --- | --- | --- |
| ①&nbsp;换脸 | 从模型的脸部贴图里挑眼睛和嘴，画上眉毛、脸红、眼泪，一个表情存一张脸 | `faces.py` | 模型的脸部贴图（不在仓库里） |
| ②&nbsp;摆姿势 | 在 Unity 里摆姿势、做动作，逐帧渲染成透明底的图 | 不在仓库里 | 模型、着色器 |
| ③&nbsp;合成 | 加渐变背景和小符号，缩到 240×320，存成 PNG 和 GIF | `compose.py`、`compose_all.py` | 第 ② 步渲染出来的图 |

## 📄 每个文件干什么

| 文件 | 干什么 |
| --- | --- |
| `faces.py` | 第 ① 步。按配方拼出每一张脸：表情的脸，还有动画里眨眼、说话要换的脸 |
| `symbols.py` | 背景的渐变色和小符号（闪电、问号、Zzz、爱心……），静态图和动画共用 |
| `compose.py` | 第 ③ 步，静态图：背景 + 角色 + 小符号，出 24 张图和一张总览 |
| `compose_anim.py` | 第 ③ 步，一段动画：小符号跟着动作一起动，出 GIF 和单帧 |
| `compose_all.py` | 第 ③ 步，全部动画：对 24 个表情各跑一遍 `compose_anim.py`，再拼一张总览 |
| [`recipes/`](recipes/README.zh.md) | 配方：上面这些脚本读的 JSON |

## ▶️ 怎么运行

```bash
cd assets/characters/src

# ① 脸：表情的 24 张，动画要换的 70 张
python3 faces.py <脸部贴图.png> <输出文件夹> recipes/expressions.json
python3 faces.py <脸部贴图.png> <输出文件夹> recipes/face-variants.json

# ③ 静态图
python3 compose.py <渲染图文件夹> recipes/expressions.json <输出文件夹> recipes/symbols-still.json

# ③ 全部动画
python3 compose_all.py <帧图文件夹> recipes/animations.json recipes/expressions.json recipes/symbols-anim.json <输出文件夹>
```

| 要知道的 | |
| --- | --- |
| 要装什么 | Python 3、Pillow、numpy；`compose_all.py` 拼总览视频时还要 ffmpeg |
| 字体 | 路径写在 `symbols.py` 开头，是 Linux 上的路径，换系统要改 |
| 只靠仓库跑不起来 | 缺模型的脸部贴图和 Unity 渲染出来的图，这两样不在仓库里（原因见[角色卡](../misaka/README.zh.md#credits)） |
| 输出的文件名 | 脚本出的是 `05_happy_240.png` 这样的名字；放进仓库时改成了 `05-happy.png` |
| 核对过吗 | 2026-12-24 用这里的脚本和配方重做了一遍：70 张动画用的脸、24 张静态图、24 段动画，和定稿逐帧比较，完全一样 |

<img src="../../deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🎭 屏幕上的角色</a> &nbsp;·&nbsp; <a href="recipes/README.zh.md">🧾 配方 →</a></sub></p>
