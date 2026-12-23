<!-- hardware/ — Wiring diagrams, pin map, and power design -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › 🔌 硬件</sub>

<img src="img/cover.svg" alt="硬件 hardware/：怎么接线、怎么供电" width="100%">

| | 这里放什么 | 在哪 | 什么时候开始用 |
| :-: | --- | --- | :-: |
| 🧵 | 接线图、引脚分配表 | [`wiring/`](wiring/README.zh.md) | 验货 |
| 🚙 | 底盘和车身的图纸、照片 | `chassis/` | 第 7 关 <sub>到时再建</sub> |
| 🟩 | 自己画的电源 / 主板 PCB | `pcb/` | 第 8 关 <sub>到时再建</sub> |

<sub>要买哪些元件 → [🛒 采购清单](../bom/README.zh.md) ｜ 每个元件是干嘛的 → [② 身体里有什么](../docs/2-hardware.zh.md)</sub>

<a id="power"></a>

## 🔋 供电

<img src="img/power.svg" alt="供电：电池直接给电机驱动，另一路降压到 5 V 给主控和功放" width="100%">

| | 为什么 |
| --- | --- |
| **两路分开** | 电机启动的一瞬间很吃电。分开以后，它不会把电压拉低、害主控重启 |
| **电机是 6 V 的** | 电池有 7.2 V（6 节镍氢 AA），所以在软件里限制 PWM 占空比来保护电机 |
| **还在桌面上时** | 主控用 USB 供电。电池要到第 7 关才有，这之前电机的电从哪来，在[第 3 关](../plan/3-wheels.zh.md#motor-power)定 |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="wiring/README.zh.md">🧵 接线和引脚 →</a></sub></p>
