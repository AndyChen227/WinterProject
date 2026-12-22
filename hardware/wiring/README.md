<p align="right"><a href="README.zh.md"><img src="../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.md) › [🔌 Hardware](../README.md) › 🧵 Wiring and pins</sub>

# 🧵 Wiring and pins

> Which wire goes to which pin — it's all on this page. When the wiring changes, this page changes with it.

## 🔍 For the Parts Check: follow the Xiaozhi firmware

<img src="img/checkout-breadboard.en.svg" alt="Breadboard wiring for the Parts Check: which ESP32-S3-DevKitC-1 pins the mic, amp, and screen connect to" width="100%">

| Module | Module pin | To dev board | Notes |
| --- | :-: | :-: | --- |
| 🎤 **Microphone**<br><sub>ICS-43434</sub> | `3V` | `3V3` | **3V3 only** |
| | `GND` | `GND` | |
| | `BCLK` | `GPIO5` | Bit clock |
| | `DOUT` | `GPIO6` | Data coming out of the mic |
| | `LRCL` | `GPIO4` | Left/right channel clock |
| | `SEL` | `GND` | Grounded = left channel, which is what Xiaozhi reads |
| 🔊 **Amplifier**<br><sub>MAX98357A</sub> | `Vin` | `5V` | |
| | `GND` | `GND` | |
| | `DIN` | `GPIO7` | Data going into the amp |
| | `BCLK` | `GPIO15` | |
| | `LRC` | `GPIO16` | |
| | `GAIN` `SD` | Not connected | Use defaults |
| | Screw terminal | The speaker's two wires | Cut off the speaker's plug, strip the wires, screw them in |
| 🖥️ **Screen**<br><sub>2.0" ST7789</sub> | `Vin` | `3V3` | Works on 3–5 V |
| | `GND` | `GND` | |
| | `SCK` | `GPIO21` | |
| | `MOSI` | `GPIO39` | Xiaozhi defaults to GPIO47, but on this board that pin is only 1.8 V, so [change it](../../plan/1.5-checkout.md#flash) |
| | `CS` | `GPIO41` | |
| | `RST` | `GPIO45` | Strapping pin, see [Parts Check pitfalls](../../plan/1.5-checkout.md#pitfalls) |
| | `D/C` | `GPIO40` | |
| | `BL` | `GPIO42` | Backlight |
| | `MISO` `SDCS` `3Vo` | Not connected | Only needed for the SD card |

<sub>GPIO numbers come from the default config of the Xiaozhi firmware board <code>bread-compact-wifi-lcd</code>, with only the screen's MOSI changed; the source and version are at the bottom of the <a href="../../plan/1.5-checkout.md">Parts Check</a> page.</sub>

## 🚧 Avoid these when picking pins

| Pin | Why |
| --- | --- |
| GPIO35, 36, 37 | Used by the flash and PSRAM on this board |
| GPIO47, 48 | Only 1.8 V on this board (WROOM-2), see the [datasheet](https://documentation.espressif.com/esp32-s3-wroom-2_datasheet_cn.pdf) |
| GPIO0, 3, 45, 46 | Strapping pins — their level at power-on affects boot |
| GPIO19, 20 | Used by the board's built-in USB port |

## 📌 Our own pin assignment table

<sub>For the Parts Check, wire it like Xiaozhi first; whenever a later level needs a new pin, fill it in here.</sub>

| Function | Signal | GPIO | Notes |
| --- | --- | :-: | --- |
| 🎤 Microphone | BCLK / DOUT / LRCL | 5 / 6 / 4 | Same as Parts Check |
| 🔊 Amplifier | DIN / BCLK / LRC | 7 / 15 / 16 | Same as Parts Check |
| 🖥️ Screen | SCK / MOSI / CS / RST / D/C / BL | 21 / 39 / 41 / 45 / 40 / 42 | Same as Parts Check |
| 🛞 Motor driver | PWMA / AIN1 / AIN2 | TBD | Left motor, decided in Level 3 |
| | PWMB / BIN1 / BIN2 | TBD | Right motor |
| | STBY | TBD | |
| 🧮 Encoders | Left A / B, right A / B | TBD | Not used until Level 8 |
| 🔋 Battery voltage | ADC | TBD | Level 7 |
| 🔘 Button | Push-to-talk | TBD | Can use the board's BOOT button (GPIO0) for now |
| 💡 Onboard LED | RGB | 38 | v1.1 boards; the older v1.0 uses 48 |

<img src="../../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🔌 Hardware</a> &nbsp;·&nbsp; <a href="../../plan/1.5-checkout.md">🗺️ Checkpoint · Parts Check</a></sub></p>
