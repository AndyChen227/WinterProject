<sub>[🏠 首页](../../README.md) › [🛠️ 项目](../README.md) › 🐱 AI 电子宠物小车</sub>

<div align="center">

<img src="media/art/banner.svg" alt="AI 电子宠物小车" width="100%">

**一台住在桌面上的小宠物车** 🐾<br>
你跟它说话，它会用声音回答你，3.5 寸大屏上的动漫少女会跟着变表情；<br>
你说“转个圈”“往前走”，它就真的动起来！

[📝 开发计划](docs/PLAN.md) &nbsp;·&nbsp; [🛒 元件清单](hardware/BOM.md) &nbsp;·&nbsp; [🐛 调试记录](docs/devlog) &nbsp;·&nbsp; [📖 术语表](../../GLOSSARY.md)

| 📍 状态 | 🧠 主控 | 💾 小车上的程序 | ☁️ 电脑上的 AI 服务 |
| :-: | :-: | :-: | :-: |
| 准备中 | ESP32-S3 | C + FreeRTOS | Python |

</div>

---

## 🐱 认识一下它

<div align="center">
<img src="media/art/cora/cora.svg" alt="屏幕看板娘 小橙" width="260"><br>
<sub>屏幕里住着的看板娘：<b>小橙 Cora</b>（<a href="media/art/cora">角色设定</a>）</sub>
</div>

<table>
<tr>
<td align="center" width="16%"><img src="media/art/mascot-happy.svg" width="90"><br><sub>开心</sub></td>
<td align="center" width="16%"><img src="media/art/mascot-love.svg" width="90"><br><sub>喜欢你</sub></td>
<td align="center" width="16%"><img src="media/art/mascot-star.svg" width="90"><br><sub>好兴奋</sub></td>
<td align="center" width="16%"><img src="media/art/mascot-think.svg" width="90"><br><sub>想一想</sub></td>
<td align="center" width="16%"><img src="media/art/mascot-sleepy.svg" width="90"><br><sub>困了</sub></td>
<td align="center" width="16%"><img src="media/art/mascot-wink.svg" width="90"><br><sub>眨眨眼</sub></td>
</tr>
</table>

> 上面是小车本体的设想形象：奶白色的身体、粉色腰带、猫耳朵。3.5 寸屏幕里住着看板娘小橙，以后会根据聊天内容切换表情。

## ✨ 它是怎么工作的

<div align="center">
<img src="media/art/how-it-works.svg" alt="你说话 → 小车听到 → AI 想一想 → 小车回应" width="92%">
</div>

小车的“大脑”是一块巴掌大的开发板（**ESP32-S3**），负责听、说、显示表情和控制轮子；真正“思考”的部分交给电脑上的大模型（DeepSeek / Claude）。整体思路参考了开源项目“小智 AI”，但代码全部自己写。

<a id="steps"></a>

## 🗺️ 步骤与进度

| | 步骤 | 做完之后 | 对应阶段 | 状态 |
| :-: | --- | --- | :-: | :-: |
| 📦 | **1. 备齐元件，逐个验货** | 开发板、麦克风、喇叭、屏幕都在面包板上亮起来 | L0、L1 | ⬜ |
| 😊 | **2. 会做表情，会动** | 屏幕上有几种表情，轮子能前进、后退、转圈 | L2 | ⬜ |
| 🎤 | **3. 能听会说** | 能录下你的声音，也能把声音播出来 | L3 | ⬜ |
| 🧠 | **4. 接上 AI** | 你说一句话，它回答你，还会按你说的动起来 | L3、L4 | ⬜ |
| 🚗 | **5. 装成一台车** | 装上底盘和电池，满桌子跑；再慢慢加“宠物感” | L4、L5 | ⬜ |

<sub>⬜ 没开始 · 🟨 进行中 · ✅ 完成。L0–L5 是 [开发计划](docs/PLAN.md#stages) 里的六个阶段，每一步具体做什么都写在那里。</sub>

## 📚 文档导航

| | 想看什么 | 去哪里 |
| :-: | --- | --- |
| 🛒 | 要买哪些元件、在哪买、多少钱 | [hardware/BOM.md](hardware/BOM.md) |
| 📝 | 详细的开发计划（9 个板块） | [docs/PLAN.md](docs/PLAN.md) |
| 🐛 | 开发过程和踩坑记录 | [docs/devlog/](docs/devlog) |
| 🔌 | 硬件、接线和供电 | [hardware/](hardware) |
| 💾 | 小车上的程序 | [firmware/](firmware) |
| ☁️ | 电脑上的 AI 服务 | [server/](server) |
| 🎬 | 照片和演示视频 | [media/](media) |

<details>
<summary>📁 <b>文件夹结构</b>（点开看看）</summary>

```
ai-pet-car/
├── README.md        # 你正在看的介绍
├── docs/
│   ├── PLAN.md      # 开发计划：9 个板块 + L0–L5 阶段
│   └── devlog/      # 调试记录，一个问题一篇
├── hardware/
│   ├── BOM.md       # 元件清单：买什么、哪里买、多少钱
│   ├── wiring/      # 接线图、引脚分配表
│   └── pcb/         # 自己画的电源 / 主板 PCB（后期）
├── firmware/        # 小车上的程序（ESP-IDF，C 语言）
├── server/          # 电脑上的 AI 服务（Python）
└── media/           # 照片、演示视频；art/ 里是吉祥物和插图
```

</details>

---

<div align="center">
<img src="media/art/mascot-wink.svg" width="70"><br>
<sub>插图都是为这个项目原创绘制的 SVG，放在 <a href="media/art">media/art</a>；只有 <a href="media/art/fanart">fanart</a> 里是别人的同人图，授权写在那一页。</sub>
</div>

<p align="center"><sub><a href="../README.md">← 🛠️ 项目</a> &nbsp;·&nbsp; <a href="../../README.md">🏠 首页</a> &nbsp;·&nbsp; <a href="docs/PLAN.md">📝 开发计划 →</a></sub></p>
