<p align="right"><a href="4-modules.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [📖 图解](README.zh.md) › ④ 九个模块</sub>

# ④ 九个模块

<img src="img/modules.svg" alt="九个模块和它们的先后关系" width="100%">

> **路线图的八关**说的是先做什么后做什么；**九个模块**说的是东西归谁管。每一关属于哪个模块，写在[那一关的页面](../plan/README.zh.md)上。

| 模块 | 🧰&nbsp;1 | 😊&nbsp;2 | 🛞&nbsp;3 | 🎤&nbsp;4 | 📡&nbsp;5 | 🧠&nbsp;6 | 🧩&nbsp;7 | 🔋&nbsp;8 | 🎬&nbsp;9 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **第几关做** | [1](../plan/1-light.zh.md) | [2](../plan/2-face.zh.md) | [3](../plan/3-wheels.zh.md) | [4](../plan/4-voice.zh.md) | [5](../plan/5-chat.zh.md)&#8209;[6](../plan/6-command.zh.md) | [5](../plan/5-chat.zh.md)&#8209;[6](../plan/6-command.zh.md) | [6](../plan/6-command.zh.md) | [7](../plan/7-drive.zh.md) | 全程 |
| **[第 8 关](../plan/8-pet.zh.md)再加** | | 动画 | 闭环 | 唤醒词 | | 优化 | 宠物感 | PCB | |

<sub>模块 1 还包括第 1、2 关之间的[验货](../plan/1.5-checkout.zh.md)。模块 9 全程都记，第 7 关后定稿。</sub>

| | 模块 | 🎯 做成什么样 | 🔧 用到的硬件 | 📚 能练到 |
| :-: | --- | --- | --- | --- |
| 🧰&nbsp;1 | **开发环境与硬件验收** | 能编译、烧录、调试；每个元件都在面包板上验收过，以后出问题能先排除硬件 | 主控、麦克风、功放 + 喇叭、屏幕、面包板 | ESP-IDF 工程结构、GPIO、中断、menuconfig、看数据手册 |
| 😊&nbsp;2 | **表情显示** | 屏幕上有一个有性格的动漫角色，表情能被别的模块随时切换 | 2.0 寸屏（ST7789，不带触摸） | SPI、DMA、LVGL、帧率和内存的取舍 |
| 🛞&nbsp;3 | **运动控制** | 按指令运动，最后做到走得直、转得准 | TB6612FNG、带编码器的减速电机 ×2、编码器线、电机支架；装车时加轮子、万向球 | PWM（LEDC / MCPWM）、编码器计数（PCNT）、PID |
| 🎤&nbsp;4 | **音频** | 清楚地录到你的声音，流畅地播放回复 | 麦克风、功放 + 喇叭 | I2S、DMA 缓冲、环形缓冲区、音频格式 |
| 📡&nbsp;5 | **网络与通信** | 小车和电脑之间有一条稳定的双向通道，能传音频，也能传指令 | ESP32-S3 自带的 Wi-Fi | Wi-Fi 事件处理、WebSocket、协议设计、JSON 解析 |
| 🧠&nbsp;6 | **AI 大脑（服务端）** | 电脑上跑一个 Python 服务，听懂你的话，给出回答和动作 | 你的电脑 | Python 异步服务、大模型 API、function calling |
| 🧩&nbsp;7 | **系统集成与宠物行为** | 把所有模块串成一个整体，让它像宠物，不像遥控车 | 全部；可选陀螺仪、测距、触摸 | FreeRTOS 任务、队列、优先级、状态机<br><sub>面试最常追问的一块</sub> |
| 🔋&nbsp;8 | **电源与车身** | 脱离 USB，用电池在桌上自由跑，跑起来不重启 | 6 节镍氢 AA、充电器、5 V 降压、电容、开关、底盘 | 电源设计、ADC、画 PCB<br><sub>画 RF 板的经验用得上</sub> |
| 🎬&nbsp;9 | **文档与展示** | 做到哪一步都能拿出来讲，面试官 2 分钟内看懂做了什么 | | 把技术讲清楚 |

> [!TIP]
> **先后顺序以[八关](../plan/README.zh.md)为准**：模块 1 → 2 → 3 → 4 → 5 和 6 → 7 → 8。模块 9 从第一天起就随手记。

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="3-software.zh.md">← ③ 程序怎么分工</a> &nbsp;·&nbsp; <a href="README.zh.md">📖 图解</a> &nbsp;·&nbsp; <a href="../plan/README.zh.md">🗺️ 计划 →</a></sub></p>
