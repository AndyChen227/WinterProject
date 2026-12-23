<p align="right"><a href="2-hardware.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [📖 图解](README.zh.md) › ② 身体里有什么</sub>

# ② 身体里有什么

<img src="img/hardware.svg" alt="身体里有什么：ESP32-S3 主控连着麦克风、功放和喇叭、屏幕、电机，用 Wi-Fi 连电脑，电池供电" width="100%">

| | 元件 | 型号 | 怎么连到主控 | 在小车上干什么 |
| :-: | --- | --- | :-: | --- |
| 🧠 | 主控板 | ESP32-S3-DevKitC-1（WROOM-2，32 MB Flash） | | 指挥全身：听、说、显示、控制轮子 |
| 🎤 | 麦克风 | ICS-43434 | I2S | 听你说话 |
| 🔊 | 功放 + 喇叭 | MAX98357A + 3 W 4 Ω 喇叭 | I2S | 把回答说出来 |
| 🖥️ | 屏幕 | 2.0 寸 320×240 IPS（ST7789） | SPI | 显示表情和动画 |
| 🛞 | 电机驱动 + 电机 ×2 | TB6612FNG + 50:1 减速电机（带编码器） | PWM<br><sub>编码器走 PCNT</sub> | 前进、后退、转圈 |
| 🔋 | 电池 + 降压 | 6 节镍氢 AA 7.2 V + Pololu D24V50F5 | | 让它离开电线 |
| ✨ | 可选传感器 | LSM6DSOX · VL53L0X · 触摸模块 | I2C | 被拿起来、有障碍、摸头 |

<sub>价格和购买链接在 [🛒 采购清单](../bom/README.zh.md)，线具体接哪个脚在 [🧵 接线](../hardware/wiring/README.zh.md)。</sub>

## 🤔 为什么这么选

| 选了什么 | 原因 |
| --- | --- |
| ESP32-S3，不是 STM32 | 要连 Wi-Fi 跟大模型对话，它自带 Wi-Fi，内存也够跑音频和屏幕 |
| 2.0 寸小屏 | 更轻，不把车身顶高；小智固件有现成选项，新手好上手 |
| 电池分两路供电 | 电机启动时不会把电压拉低、害主控重启（[供电图](../hardware/README.zh.md#power)） |
| 先在面包板上全部跑通，再装车 | 做成的开源项目都是这个顺序 |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="1-conversation.zh.md">← ① 一次对话</a> &nbsp;·&nbsp; <a href="README.zh.md">📖 图解</a> &nbsp;·&nbsp; <a href="3-software.zh.md">③ 程序怎么分工 →</a></sub></p>
