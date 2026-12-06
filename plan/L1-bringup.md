<sub>[🏠 首页](../README.md) › [🗺️ 计划](README.md) › L1</sub>

# L1 · 上手

<img src="../assets/home/roadmap/at-L1.svg" alt="路线图：正在做 L1 上手" width="100%">

> 🎯 **做完之后**：不靠小智固件，自己写的程序能点灯、读按键、往串口打字；还有一个串口命令行，后面每个模块都能用一条命令手动触发。

| 🧩 模块 | 🔧 要用的元件 | 📚 能练到 |
| --- | --- | --- |
| 🧰 1 开发环境与硬件验收 | 主控板（上面自带 RGB 灯和按键）、USB 线 | GPIO、中断、串口、ESP-IDF 工程结构 |

<sub>配套学习 → [🔌 ESP32 入门](../study/03-esp32-basics)</sub>

## ✅ 清单

- [ ] 自己写点灯、串口、按键中断（板载 RGB 灯：v1.1 版在 GPIO38，老版 v1.0 在 GPIO48，看板子上印的版本）
- [ ] 串口命令行：后面每个模块都能用命令手动触发
- [ ] 一张引脚分配表（[`hardware/wiring/`](../hardware/wiring) 下），避开 GPIO35–37

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 💡 | 灯按自己写的节奏亮灭 |
| 🔘 | 按一下按键，程序立刻有反应（用的是中断，不是一直问） |
| ⌨️ | 在串口里敲一条命令，板子照着做 |

## 🪜 详细步骤

_开始做这一站时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="L0-checkout.md">← L0 硬件验收</a> &nbsp;·&nbsp; <a href="README.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="L2-face-wheels.md">L2 表情 + 电机 →</a></sub></p>
