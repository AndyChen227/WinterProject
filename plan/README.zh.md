<!-- plan/ — Build roadmap: eight levels, one page each -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › 🗺️ 计划</sub>

<img src="img/cover.svg" alt="计划 plan/：八关，一关一页，做完打勾" width="100%">

> 从「灯会亮」到「像宠物」，分成八关，一关一页。**做完一条打一个勾，一页全勾完，就把[首页的路线图](../README.zh.md#now)往前挪一格。**

<img src="img/stairs.svg" alt="八关台阶：会亮、有脸、会动、会听会说、会聊天、听指挥、下地跑、像宠物，一关只学一样新东西" width="100%">

| 关 | 名字 | 做完你会看到 | 只学一样新东西 | 难度 |
| :-: | --- | --- | --- | :-: |
| 1 | [**会亮**](1-light.zh.md) | 按一下按键，灯换颜色；电脑上能看到它打印的字 | GPIO | ★ |
| 🔍 | [**验货**](1.5-checkout.zh.md)<br><sub>检查站</sub> | 烧上别人做好的小智固件，麦克风、喇叭、屏幕都是好的 | 不学新的，也不写代码 | — |
| 2 | [**有脸**](2-face.zh.md) | 屏幕上有一张脸，会换表情、会眨眼 | SPI，加现成的图形库 | ★★ |
| 3 | [**会动**](3-wheels.zh.md) | 一条命令，电机就转：前进、后退、转圈，到时间自己停 | PWM | ★★ |
| 4 | [**会听会说**](4-voice.zh.md) | 录 3 秒你的声音，再原样播出来 | I2S，加数组和缓冲区 | ★★★ |
| 5 | [**会聊天**](5-chat.zh.md) | 按住按键说一句话，它用声音回答你<br><sub>回答来自 DeepSeek / Claude</sub> | Wi-Fi，加电脑上的 Python 服务 | ★★★ |
| 6 | [**听指挥**](6-command.zh.md) | 说「转个圈」它就转，说话时表情跟着变 | FreeRTOS 多任务 | ★★★★ |
| 7 | [**下地跑**](7-drive.zh.md) | 拔掉线在桌上跑，不重启，断网自己停 | 供电 | ★★★ |
| 8 | [**像宠物**](8-pet.zh.md)<br><sub>挑着做</sub> | 喊名字就醒，没人理会发呆，摸头有反应，难题也答得好 | 每条各学一样 | ★★★&nbsp;起 |

## 📏 三条规矩

| 1️⃣ 一关只学一样新东西 | 2️⃣ 做完要看得见、听得到 | 3️⃣ 只把正在做的这一关写细 |
| :-: | :-: | :-: |
| 上一关没做稳，不开下一关 | 拍下来，记进 [`journal/`](../journal/README.zh.md) | 后面的关，做到了再补详细步骤 |

> [!TIP]
> **为什么是这个顺序**：先在面包板上把每样东西单独跑通（第 1–6 关），软件全能用了再装上车身（第 7 关）。做成的开源项目（小智 xiaozhi-esp32、ESP-SparkBot、aibot、esp32-s3-ai-robot 等）都是这么走的，调研见[这份文档](https://claude.ai/artifact/2MzYh5NDjD8tnHYwonAe8V)。
>
> **为什么先点灯、后验货**：第 1 关只要一块主控板和一根线，板子一到就能开始；验货要等麦克风、功放、屏幕到货并焊好排针。

<sub>每一关属于[九个模块](../docs/4-modules.zh.md)里的哪一个，写在那一页上方的小表里。</sub>

<a id="show"></a>

## 🎬 一路上都在做：把它讲清楚

<img src="../assets/stickers/go.svg" alt="开工！" width="120" align="right">

这是第 9 个模块「文档与展示」，不属于哪一关，从第一天起随手做：

- [ ] 每个模块做完写一篇踩坑记录（[`journal/pitfalls/`](../journal/pitfalls/README.zh.md)）：遇到什么问题、怎么定位、怎么解决
- [ ] 系统框图和接线图（[`hardware/`](../hardware/README.zh.md)）
- [ ] 实测数据：对话延迟、峰值电流、续航、帧率
- [ ] 演示视频（传到 B 站 / YouTube，链接放首页成绩单）
- [ ] [首页「成绩单」](../README.zh.md#results)填上数据
- [ ] 中英文简历各写一条项目经历

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="1-light.zh.md">第 1 关 · 会亮 →</a></sub></p>
