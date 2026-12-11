<p align="right"><a href="6-command.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 6 关</sub>

# 第 6 关 · 听指挥

<img src="../assets/home/roadmap/at-6.svg" alt="路线图：现在在第 6 关「听指挥」" width="100%">

> 🎯 **做完之后**：你说「转个圈」「往前走」，电机就照着转；听的时候、想的时候、说的时候，脸上的表情各不一样。这时它还在面包板上，下一关才装成车。

<img src="img/level-6.svg" alt="第 6 关：不加新零件，把前五关的脸、电机、耳朵、大脑串起来；只学 FreeRTOS 多任务，几件事同时做；做完说转个圈它就转，说话的时候表情跟着变" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★★★ | [FreeRTOS](../study/04-freertos/README.zh.md)：任务、队列、优先级<br>[C 进阶](../study/02-c-advanced/README.zh.md)：函数指针、回调 | 🧠 6 AI 大脑<br>📡 5 网络与通信<br>🧩 7 系统集成 |

<sub>这一关搭出来的整体结构 → [③ 程序怎么分工](../docs/3-software.zh.md)</sub>

## ✅ 清单

**① 让大模型能下指令**

- [ ] function calling：定义 `move`、`spin`、`set_emotion` 等工具，大模型决定什么时候调用

**② 定好小车和电脑怎么说话**

- [ ] 定一个简单协议：音频帧、文字、动作指令（JSON）、心跳各用什么格式

**③ 把程序拆成几个任务**

- [ ] FreeRTOS 拆成音频、网络、显示、电机几个任务，定好优先级并写下理由
- [ ] 任务之间用队列传消息（例如服务端的动作指令 → 电机任务的动作队列）

**④ 整台车只有一个状态**

- [ ] 整机状态机：待机 → 听 → 想 → 说 / 动 → 待机，每个状态有对应表情

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🗣️ | 说「转个圈」，两个电机一正一反地转；说「往前走」，一起往前转，到时间自己停 |
| 😊 | 听、想、说的时候，屏幕上的表情跟着换 |
| 🔁 | 一边说话一边转电机，声音不卡 |
| 🏆 | [首页成绩单](../README.zh.md#results)填上了支持的动作 |
| 📸 | 录一段，记进当天的[记录](../journal/README.zh.md) |

## ⚠️ 先知道这几个坑

<sub>这一关还远，下面是推测，做到了再按实际情况改。</sub>

| 可能遇到 | 怎么办 |
| --- | --- |
| 一边播声音一边动，声音就卡 | 看看音频任务的优先级是不是太低 |
| 跑一会儿就崩，日志里提到栈溢出 | 那个任务的栈给小了，调大再试 |
| 没让它动，它也动 | 把每个工具「什么时候才该用」写进工具说明和 system prompt |

## 🪜 详细步骤

_开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="5-chat.zh.md">← 第 5 关 · 会聊天</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="7-drive.zh.md">第 7 关 · 下地跑 →</a></sub></p>
