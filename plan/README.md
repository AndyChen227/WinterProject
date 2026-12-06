<!-- plan/ — Build roadmap: six stages, L0 to L5 -->

<sub>[🏠 首页](../README.md) › 🗺️ 计划</sub>

<img src="img/cover.svg" alt="计划 plan/：六站路，一站一页，做完打勾" width="100%">

> 一站一页：做完之后什么样、要用哪些元件、清单、怎么算过关。**做完一条打一个勾，一页全勾完就把[首页的路线图](../README.md#now)往前挪一站。**

| 站 | 名字 | 做完之后 | 主要模块 |
| :-: | --- | --- | :-: |
| [**L0**](L0-checkout.md) | 硬件验收 | 元件在面包板上全亮，烧上小智固件能对话 | 🧰 |
| [**L1**](L1-bringup.md) | 上手 | 自己写的程序能点灯、读按键、往串口打字 | 🧰 |
| [**L2**](L2-face-wheels.md) | 表情 + 电机 | 屏幕有 3–4 种表情，轮子能前进、后退、转圈 | 😊 🛞 |
| [**L3**](L3-voice.md) | 听和说 + 最小服务端 | 按住按键说一句话，它用声音回答你 | 🎤 📡 🧠 |
| [**L4**](L4-drive.md) | 语音控制 + 上车 | 听指令做动作；装上底盘和电池，满桌子跑 | 🧠 📡 🧩 🔋 |
| [**L5**](L5-polish.md) | 完善（挑着做） | 唤醒词、传感器、走得直转得准，越来越像宠物 | 全部 |

<sub>🧰 😊 🛞 🎤 📡 🧠 🧩 🔋 是[九个模块](../docs/4-modules.md)的图标，每一站的清单按模块分组。</sub>

> [!TIP]
> **为什么是这个顺序**：先在面包板上把所有模块跑通，软件全部能用了再装上车身。做成的开源项目（小智 xiaozhi-esp32、ESP-SparkBot、aibot、esp32-s3-ai-robot 等）都是这么走的，调研见[这份文档](https://claude.ai/artifact/2MzYh5NDjD8tnHYwonAe8V)。

<a id="show"></a>

## 🎬 一路上都在做：把它讲清楚

<img src="../assets/stickers/go.svg" alt="开工！" width="120" align="right">

这是第 9 个模块「文档与展示」，不属于哪一站，从第一天起随手做：

- [ ] 每个模块做完写一篇踩坑记录（[`journal/pitfalls/`](../journal/pitfalls)）：遇到什么问题、怎么定位、怎么解决
- [ ] 系统框图和接线图（[`hardware/`](../hardware)）
- [ ] 实测数据：对话延迟、峰值电流、续航、帧率
- [ ] 演示视频（传到 B 站 / YouTube，链接放首页成绩单）
- [ ] [首页「成绩单」](../README.md#results)填上数据
- [ ] 中英文简历各写一条项目经历

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="L0-checkout.md">L0 硬件验收 →</a></sub></p>
