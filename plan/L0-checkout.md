<sub>[🏠 首页](../README.md) › [🗺️ 计划](README.md) › L0</sub>

# L0 · 硬件验收

<img src="../assets/home/roadmap/at-L0.svg" alt="路线图：正在做 L0 硬件验收" width="100%">

> 🎯 **做完之后**：第一批元件全部在面包板上验收过，烧上小智固件能和 xiaozhi.me 对话、屏幕上有表情。以后出了问题，可以先排除「元件是坏的」。

| 🧩 模块 | 🔧 要用的元件 | 📚 能练到 |
| --- | --- | --- |
| 🧰 1 开发环境与硬件验收 | 主控、麦克风、功放 + 喇叭、屏幕、面包板、跳线、Micro-USB 数据线 | ESP-IDF 工程结构、menuconfig、看数据手册 |

<sub>元件到了没 → [🧾 下单记录](../bom/orders.md) ｜ 哪些要先焊排针 → [🪛 哪些要焊](../bom/details.md#solder)</sub>

## ✅ 清单

- [ ] 装好 ESP-IDF v6.x，能编译、烧录、看串口日志
- [ ] 面包板接好主控、麦克风、功放、2.0 寸屏，编译烧录小智的 `bread-compact-wifi-lcd`，能和 xiaozhi.me 对话

## 🧵 怎么接线

<img src="../hardware/wiring/img/l0-breadboard.svg" alt="L0 面包板接线：麦克风、功放、屏幕接到 ESP32-S3-DevKitC-1 的哪些引脚" width="100%">

<sub>逐根线的表格在 [🧵 接线和引脚](../hardware/wiring)。</sub>

## 🔥 烧小智固件时选什么

| 设置 | 选 |
| --- | --- |
| 板子类型 | `Bread Compact Wi-Fi + LCD (面包板)`，也就是 `bread-compact-wifi-lcd` |
| 屏幕类型 | `ST7789 240*320, IPS` |
| 分区表 | 16 MB |

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🖥️ | 屏幕亮了，上面有表情 |
| 🎤 | 对它说话，xiaozhi.me 能听懂 |
| 🔊 | 喇叭里有回答，声音不破 |

<a id="pitfalls"></a>

## ⚠️ 先知道这几个坑

| 可能遇到 | 怎么办 |
| --- | --- |
| 麦克风接了 5 V | **只能接 3V3**，它最高只吃 3.6 V |
| 电脑认不出开发板 | 多半是 USB 线只能充电。换一根写明能传数据的 |
| 板载 RGB 灯不亮 | 正常。小智默认灯在 GPIO48，v1.1 的板子灯在 GPIO38，不影响验收 |
| 一播声音就重启 | 多半是 USB 供电不够或线不好，先把音量调小 |
| 接上屏幕后板子不启动 | **推测，没实测**：屏幕 RST 接的 GPIO45 是启动配置脚。先拔掉 RST 那根线再上电试试，这块屏自带上电复位，RST 可以不接 |

<details>
<summary>📎 <b>这一页的引脚和设置是从哪来的</b></summary>

| 内容 | 来源 |
| --- | --- |
| GPIO 号、采样率 | 小智固件 [`bread-compact-wifi-lcd/config.h`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h)（2026-12-06 读的版本） |
| 麦克风、功放的接法和供电提醒 | 小智官方的 [ESP32-S3 面包板教程](https://docs.xiaozhi.me/zh/hardware/breadboard-esp32-s3.html) |
| 模块引脚的名字 | Adafruit 的引脚说明：[麦克风](https://learn.adafruit.com/adafruit-i2s-mems-microphone-breakout)、[功放](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts)、[屏幕](https://learn.adafruit.com/2-0-inch-320-x-240-color-ips-tft-display/pinouts) |

小智的固件一直在更新，接线前对一下你下载的那个版本。

</details>

## 🪜 详细步骤

_开始做这一站时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="README.md">← 🗺️ 计划</a> &nbsp;·&nbsp; <a href="L1-bringup.md">L1 上手 →</a></sub></p>
