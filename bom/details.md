<p align="right"><a href="details.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › [🛒 Parts](README.md) › 📝 Details</sub>

# 📝 Details: read when you need them

> The main parts page only covers "what to buy, what it costs, what it's for." The fine print on models, the out-of-stock traps I hit, and what to do when things arrive all live here.

[Before you order](#notice) · [Why the screen changed to 2.0"](#screen) · [Model fine print](#fine) · [What needs soldering on arrival](#solder)

<a id="notice"></a>

## ⚠️ Before you order

| | Watch out for | What to do |
| :-: | --- | --- |
| 🎤 | The ICS-43434 mic is **marked discontinued by Adafruit**, though still in stock for now | If it's gone, switch to the Adafruit SPH0645 (#3421) — wiring and usage are basically the same |
| 🧠 | Make sure the main board is exactly `ESP32-S3-DevKitC-1-N16R8` | Don't get off-brand third-party boards. On 2026-12-17, because Mouser is out of stock, switched to the WROOM-2 Adafruit #5364: its GPIO47 and 48 are 1.8 V ([Espressif WROOM-2 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-2_datasheet_en.pdf)), so the screen MOSI on GPIO47 in the wiring table must move; fix the wiring table before it arrives |
| 🔌 | This main board has a **Micro-USB** port | You need a Micro-USB cable that supports data |
| 🔋 | This battery comes with a Deans (T-style) connector by default | Buy the matching male plug, or switch to the XT30 version — keep it consistent with the "capacitors, switch, connectors" item |
| 🧯 | LiPo safety | Charge only with a balance charger, inside the safe bag, and never unattended; stop using any battery that swells |

<details>
<summary>🧠 <b>Why the N16R8 main board, and what the backups are</b></summary>

- The originally planned N8R8 is discontinued, and the external-antenna 1U-N8R8 is out of stock at DigiKey until 2027-02.
- The N16R8 is Espressif's newer official board: 3.3 V, onboard antenna, 16 MB Flash + 8 MB PSRAM. On 2026-12-04 Mouser had 0 in stock with 91 incoming, expected 12-10, so it's a backorder.
- Backup 1: Waveshare `ESP32-S3-DEV-KIT-N16R8-M` ($10.99, pin-compatible with the DevKitC-1, USB-C, but only ships from Shenzhen, so shipping is expensive).
- Backup 2: Adafruit Metro ESP32-S3 #5500 ($24.95, in stock, but it can't plug straight into a breadboard, and I'd have to change Xiaozhi's pin config myself).
- Backup 3 (ordered 2026-12-16): Adafruit `ESP32-S3-DevKitC-1` WROOM-2 #5364 (official Espressif board, 32 MB flash, $19.95 in stock, Micro-USB). The page title says 16 MB PSRAM but the description says 8 MB — not verified.

</details>

<a id="screen"></a>

## 🖥️ Why the screen changed to 2.0"

<sub>Changed on 2026-12-04. The original plan was a Waveshare 3.5" touchscreen (ST7796S).</sub>

| Reason | Details |
| --- | --- |
| Lighter | The car is mainly about moving; the screen only needs to show one character's portrait and expressions. A small screen doesn't make the body tall |
| Cheaper shipping | The old one only ships from Shenzhen, $35+ shipping; Adafruit ships within the US and had stock at the time |
| Easier to start | Xiaozhi AI firmware has a ready-made `ST7789 240*320` option (it's even the default), and ESP-IDF and LVGL both have ST7789 drivers |
| Looks good | IPS panel, so colors don't wash out when viewed from the side |
| Trade-off | No touch. For "head pats," use the capacitive touch module from the optional list, stuck on the car's shell |

<sub>Similar small screens I compared (all Adafruit, all with ready-made Xiaozhi options): 1.54" 240×240 #3787, 1.69" 280×240 rounded #5206, 1.28" round GC9A01 #6178.</sub>

<a id="fine"></a>

## 🔎 Model fine print

| Part | Fine print |
| --- | --- |
| Main board | Module WROOM-1-N16R8; Mouser part no. 356-ESP32S3DKC1N16R8 |
| Screen | Adafruit #4311, ST7789 driver, SPI; 59.2 × 35.5 × 3.7 mm, 13.5 g; Mouser part no. 485-4311 |
| Motor | Pololu #5160: 50:1 Micro Metal Gearmotor HP 6V, 12 CPR encoder (back connector) |
| Encoder cable | Pololu #4763, connector on one end, loose wires on the other |
| Motor bracket | Pololu #989, black pair, with 4 sets of #2-56 screws and nuts; the 32 mm wheels don't have recessed hubs, so the standard version works |
| Battery | Gens ace 2S 7.4 V 1000 mAh 45C LiPo battery |
| Jumper wires | Adafruit #758; out of stock on Adafruit's site, same part via DigiKey 1528-1154-ND |
| Wire strippers | The originally planned Klein 11057 went up to $31.45 at DigiKey, so I switched to Jonard |

<a id="solder"></a>

## 🪛 What needs soldering on arrival

<sub>Most small modules ship with loose pin headers; they need soldering before they'll plug into a breadboard.</sub>

| Part | Solder? | Notes |
| --- | :-: | --- |
| Main board | ✅ Usually not | Espressif's official dev boards usually come with headers already soldered (the product page doesn't say; check on arrival) |
| Microphone | 🔥 Yes | Solder pin headers (Adafruit's page doesn't say whether headers are included; check on arrival) |
| Amplifier | 🔥 Yes | Solder the included headers; the speaker output is a pre-soldered screw terminal |
| Speaker | ✅ No | The leads end in a JST PH 2-pin plug, which doesn't fit the amp's screw terminal: cut off the plug, strip the wires, and screw them in |
| Screen | 🔥 Yes | Headers are loose; solder them on to use the breadboard |
| Motor driver | 🔥 Yes | Solder the included 1×16 header |
| Motor + encoder | 🔥 Yes | The encoder cable has a connector on one end and loose 28 AWG wires on the other; solder those to headers to use the breadboard. Motor power also runs through this cable (red M1, black M2), so you need it even just to spin the motors in Level 3 |
| 5 V regulator | 🔥 Yes | Solder the included 5-pin header, or solder input / output wires directly |
| Battery | 🔥 Yes | The battery has a Deans (T-style) plug; solder the matching male plug onto the power leads |
| Capacitors, switch, connectors | 🔥 Yes | Soldered onto the power leads when building the car |
| IMU (optional) | ✅ No | Solder-free via a STEMMA QT cable (sold separately, ~$1) |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="tools.md">← 🧰 Tools</a> &nbsp;·&nbsp; <a href="README.md">🛒 Parts</a> &nbsp;·&nbsp; <a href="../plan/1.5-checkout.md">🗺️ Checkpoint · Parts Check →</a></sub></p>
