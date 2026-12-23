<p align="right"><a href="README.md"><img src="../../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🔌 硬件](../README.zh.md) › 🧵 接线和引脚</sub>

# 🧵 接线和引脚

> 哪根线接哪个脚，都记在这一页。线一改，这里跟着改。

## 🔍 验货时：照小智固件接

<img src="img/checkout-breadboard.svg" alt="验货时的面包板接线：麦克风、功放、屏幕接到 ESP32-S3-DevKitC-1 的哪些引脚" width="100%">

| 模块 | 模块上的脚 | 接到开发板 | 备注 |
| --- | :-: | :-: | --- |
| 🎤 **麦克风**<br><sub>ICS-43434</sub> | `3V` | `3V3` | **只能接 3V3** |
| | `GND` | `GND` | |
| | `BCLK` | `GPIO5` | 位时钟 |
| | `DOUT` | `GPIO6` | 麦克风往外送的数据 |
| | `LRCL` | `GPIO4` | 左右声道时钟 |
| | `SEL` | `GND` | 接地 = 左声道，小智读的就是左声道 |
| 🔊 **功放**<br><sub>MAX98357A</sub> | `Vin` | `5V` | |
| | `GND` | `GND` | |
| | `DIN` | `GPIO7` | 送给功放的数据 |
| | `BCLK` | `GPIO15` | |
| | `LRC` | `GPIO16` | |
| | `GAIN` `SD` | 不接 | 用默认值 |
| | 螺丝端子 | 喇叭的两根线 | 剪掉喇叭的插头，剥线后拧进去 |
| 🖥️ **屏幕**<br><sub>2.0 寸 ST7789</sub> | `Vin` | `3V3` | 3–5 V 都能用 |
| | `GND` | `GND` | |
| | `SCK` | `GPIO21` | |
| | `MOSI` | `GPIO39` | 小智默认是 GPIO47，这块板上它只有 1.8 V，[要改](../../plan/1.5-checkout.zh.md#flash) |
| | `CS` | `GPIO41` | |
| | `RST` | `GPIO45` | 启动配置脚，见[验货的坑](../../plan/1.5-checkout.zh.md#pitfalls) |
| | `D/C` | `GPIO40` | |
| | `BL` | `GPIO42` | 背光 |
| | `MISO` `SDCS` `3Vo` | 不接 | 读 SD 卡才用 |

<sub>GPIO 号来自小智固件 <code>bread-compact-wifi-lcd</code> 的默认配置，只有屏幕 MOSI 改过；来源和版本写在<a href="../../plan/1.5-checkout.zh.md">验货</a>那一页最下面。</sub>

## 🚧 挑引脚时绕开这些

| 引脚 | 为什么 |
| --- | --- |
| GPIO35、36、37 | 这块板的 Flash 和 PSRAM 占着 |
| GPIO47、48 | 这块板（WROOM-2）上只有 1.8 V，见[数据手册](https://documentation.espressif.com/esp32-s3-wroom-2_datasheet_cn.pdf) |
| GPIO0、3、45、46 | 启动配置脚，上电那一刻的电平会影响启动 |
| GPIO19、20 | 板子自带的 USB 口占着 |

## 📌 我们自己的引脚分配表

<sub>验货时先照小智的接；之后哪一关用到新的引脚，就在这里填上。</sub>

| 功能 | 信号 | GPIO | 备注 |
| --- | --- | :-: | --- |
| 🎤 麦克风 | BCLK / DOUT / LRCL | 5 / 6 / 4 | 沿用验货时的 |
| 🔊 功放 | DIN / BCLK / LRC | 7 / 15 / 16 | 沿用验货时的 |
| 🖥️ 屏幕 | SCK / MOSI / CS / RST / D/C / BL | 21 / 39 / 41 / 45 / 40 / 42 | 沿用验货时的 |
| 🛞 电机驱动 | PWMA / AIN1 / AIN2 | 待定 | 左电机，第 3 关定 |
| | PWMB / BIN1 / BIN2 | 待定 | 右电机 |
| | STBY | 待定 | |
| 🧮 编码器 | 左 A / B，右 A / B | 待定 | 第 8 关才用 |
| 🔋 电池电压 | ADC | 待定 | 第 7 关 |
| 🔘 按键 | 按住说话 | 待定 | 可以先用板上的 BOOT 键（GPIO0） |
| 💡 板载灯 | RGB | 38 | v1.1 的板子；老版 v1.0 是 48 |

<img src="../../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🔌 硬件</a> &nbsp;·&nbsp; <a href="../../plan/1.5-checkout.zh.md">🗺️ 检查站 · 验货</a></sub></p>
