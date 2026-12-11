<p align="right"><a href="README.md"><img src="../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.en.md) › [📚 Study](../README.en.md) › 03 · ESP32 Basics</sub>

# 🔌 03 · ESP32 Basics

> Writing C on a real chip: blink an LED, read buttons, drive the screen and motors, connect to Wi-Fi.

| 🗓️ When | 🔧 Hardware | 🧰 Tools | 🎯 Done when |
| --- | --- | --- | --- |
| Winter break weeks 1–3 | ESP32-S3-DevKitC-1-N16R8<br><sub>Purchase info in the [parts list](../../bom/README.en.md)</sub> | ESP-IDF<br><sub>Official framework, installed via the VS Code extension</sub> | The screen shows faces<br>The motors go forward, backward, and in circles<br>Buttons switch between them |

> [!TIP]
> **Why not STM32**: The pet car needs Wi-Fi to hold conversations with a large language model (LLM). The ESP32-S3 has Wi-Fi built in and enough memory for audio and the screen. Concepts like interrupts, timers, and I2C/SPI carry over between both chips, so you can still talk about them when an interview asks about STM32.

## 📒 Notes

| # | Topic | Note | Code | Date | Mastery |
| :-: | --- | :-: | :-: | :-: | :-: |
| | <sub>No notes yet; add a row here after finishing the first topic</sub> | | | | |

<sub>✍️ Start a new note by copying the [note template](../NOTE_TEMPLATE.md), then add a row to this table. Full flow on the [Study page](../README.en.md#flow).</sub>

## 🧠 Topics

### Dev environment
- [ ] Install ESP-IDF (VS Code extension); build and flash the `hello_world` example
- [ ] `idf.py build / flash / monitor`, reading the serial log
- [ ] Configure the project with `menuconfig`, enable PSRAM
- [ ] Understand the structure of an ESP-IDF project: `main/`, `components/`, `CMakeLists.txt`

### Peripherals
- [ ] GPIO: light an LED, read a button
- [ ] GPIO interrupts: button interrupt
- [ ] UART: serial send/receive
- [ ] LEDC / MCPWM: PWM for motor speed and direction
- [ ] SPI: drive the ST7789 2.0" screen (320×240)
- [ ] LVGL (or drawing directly): show face images and simple animations on the screen
- [ ] I2S: record with the ICS-43434 mic, play through the MAX98357A to the speaker
- [ ] I2C: read a sensor (optional)
- [ ] Wi-Fi: connect to a router, send an HTTP request
- [ ] NVS: keep settings across power loss (e.g. the Wi-Fi password)

### Concepts
- [ ] Interrupts and callbacks; no slow work inside an interrupt
- [ ] Polling vs. interrupts vs. DMA
- [ ] Flash vs. PSRAM, and why large data goes in PSRAM

## 💪 Practice ideas

For each peripheral, put a minimal runnable example under `code/`, and record the wiring (which pin goes where) and key config in the note.

---

<p align="center"><sub><a href="../02-c-advanced/README.en.md">← 📗 02 · Advanced C</a> &nbsp;·&nbsp; <a href="../README.en.md">📚 Study</a> &nbsp;·&nbsp; <a href="../04-freertos/README.en.md">⚙️ 04 · FreeRTOS →</a></sub></p>
