<p align="right"><a href="1-light.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [🗺️ Roadmap](README.en.md) › Level 1</sub>

# Level 1 · Light Up

<img src="../assets/home/roadmap/at-1.en.svg" alt="Roadmap: currently at Level 1, Light Up" width="100%">

> 🎯 **When it's done**: press the button on the board and the light changes color; the computer shows text it prints, and I can type commands to control it. All C code I wrote myself.

<img src="img/level-1.en.svg" alt="Level 1: uses the main board and a USB data cable; teaches only GPIO, where one pin is one switch; when done, pressing the button changes the light's color and the computer shows text it prints" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★ | [C Basics](../study/01-c-basics/README.en.md): variables, `if`, loops, functions<br>[ESP32 Basics](../study/03-esp32-basics/README.en.md): dev environment, GPIO, button interrupts, serial | 🧰 1 Dev environment & hardware check |

<sub>Have the board and cable arrived? → [🧾 Order log](../bom/orders.en.md) ｜ Where the code goes → [💾 firmware/](../firmware/README.en.md)</sub>

## ✅ Checklist

**① Install the tools**

- [ ] Install ESP-IDF v6.x; able to build, flash, and read the serial log

**② Make it print, make the light turn on**

- [ ] Write serial printing myself
- [ ] Write LED blinking myself (onboard RGB LED: GPIO38 on v1.1, GPIO48 on the older v1.0; check the version printed on the board)

**③ Make it listen to the button**

- [ ] Write a button interrupt myself: one press, the light changes color

**④ Leave a "remote control"**

- [ ] Serial command line: every later module can be triggered by hand with a command

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 💡 | The light blinks to a rhythm I wrote |
| 🔘 | One press and the light changes color right away (using an interrupt, not constant polling) |
| ⌨️ | Type a command in the serial console and the board does it |
| 📸 | Film a short clip and log it in that day's [journal](../journal/README.en.md) |

<a id="pitfalls"></a>

## ⚠️ Known pitfalls

| You might hit | What to do |
| --- | --- |
| The computer doesn't recognize the dev board | Most likely a charge-only USB cable; swap in one that says it carries data. The board has two Micro-USB ports; start with the one the official guide calls USB-to-UART |
| Pulling the LED pin high doesn't light it | The onboard light is an "addressable" RGB LED, so color data has to be sent in its format. Use ESP-IDF's `led_strip` component; the official `blink` example does exactly this |
| Pin number is right but still no light | Double-check the board version: v1.0 is GPIO48, v1.1 is GPIO38 |
| Program doesn't run if the button is held at power-on | That button is the BOOT key, on GPIO0 (a strapping pin). Don't press it at power-on or reset; only use it as a normal button once the program is running |
| One press makes the color jump several times | Buttons bounce. Ignore triggers that come too close together (within a few tens of milliseconds) |
| Printing inside the interrupt handler crashes the program | In the interrupt, only note "it was pressed"; do the printing and color change outside |

<details>
<summary>📎 <b>Where the pins on this page come from</b></summary>

| What | Source |
| --- | --- |
| RGB LED pin and type, the two USB ports, what the BOOT key does | Espressif's [ESP32-S3-DevKitC-1 user guide](https://docs.espressif.com/projects/esp-dev-kits/zh_CN/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) (checked 2026-12-06) |
| BOOT key on GPIO0 | `BOOT_BUTTON_GPIO` in the Xiaozhi firmware's [`config.h`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h) |

All of these come from documentation; not yet tried on my own board.

</details>

## 🪜 Step-by-step

_Once the board arrives and I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="README.en.md">← 🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="1.5-checkout.en.md">Checkpoint · Parts Check →</a></sub></p>
