<p align="right"><a href="4-modules.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [📖 Guide](README.en.md) › ④ Nine modules</sub>

# ④ Nine modules

<img src="img/modules.en.svg" alt="The nine modules and the order they depend on each other" width="100%">

> **The eight levels of the roadmap** say what gets built first and what comes later; **the nine modules** say which part owns what. Which module each level belongs to is written on [that level's page](../plan/README.en.md).

| Module | 🧰&nbsp;1 | 😊&nbsp;2 | 🛞&nbsp;3 | 🎤&nbsp;4 | 📡&nbsp;5 | 🧠&nbsp;6 | 🧩&nbsp;7 | 🔋&nbsp;8 | 🎬&nbsp;9 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Built in level** | [1](../plan/1-light.en.md) | [2](../plan/2-face.en.md) | [3](../plan/3-wheels.en.md) | [4](../plan/4-voice.en.md) | [5](../plan/5-chat.en.md)&#8209;[6](../plan/6-command.en.md) | [5](../plan/5-chat.en.md)&#8209;[6](../plan/6-command.en.md) | [6](../plan/6-command.en.md) | [7](../plan/7-drive.en.md) | Throughout |
| **Added in [Level 8](../plan/8-pet.en.md)** | | Animations | Closed loop | Wake word | | Optimization | Pet feel | PCB | |

<sub>Module 1 also covers the [Parts Check](../plan/1.5-checkout.en.md) between Levels 1 and 2. Module 9 is recorded all the way through and finalized after Level 7.</sub>

| | Module | 🎯 Goal | 🔧 Hardware used | 📚 What I'll practice |
| :-: | --- | --- | --- | --- |
| 🧰&nbsp;1 | **Dev environment & hardware check** | Can build, flash, and debug; every part has been checked on the breadboard, so hardware can be ruled out first when something goes wrong later | Main board, microphone, amp + speaker, screen, breadboard | ESP-IDF project structure, GPIO, interrupts, menuconfig, reading datasheets |
| 😊&nbsp;2 | **Face display** | An anime character with personality on the screen, whose face other modules can switch at any time | 2.0" screen (ST7789, no touch) | SPI, DMA, LVGL, trade-offs between frame rate and memory |
| 🛞&nbsp;3 | **Motion control** | Moves on command, and eventually drives straight and turns accurately | TB6612FNG, gear motors with encoders ×2, encoder cables, motor brackets; wheels and a caster ball when building the car | PWM (LEDC / MCPWM), encoder counting (PCNT), PID |
| 🎤&nbsp;4 | **Audio** | Records your voice clearly and plays replies smoothly | Microphone, amp + speaker | I2S, DMA buffers, ring buffers, audio formats |
| 📡&nbsp;5 | **Network & communication** | A stable two-way channel between the car and the computer that carries both audio and commands | ESP32-S3's built-in Wi-Fi | Wi-Fi event handling, WebSocket, protocol design, JSON parsing |
| 🧠&nbsp;6 | **AI brain (server side)** | A Python service on the computer that understands what you say and comes back with a reply and moves | Your computer | Async Python services, LLM APIs, function calling |
| 🧩&nbsp;7 | **System integration & pet behavior** | Tie all modules into one whole, so it feels like a pet, not a remote-control car | Everything; optional gyroscope, distance sensor, touch | FreeRTOS tasks, queues, priorities, state machines<br><sub>The part interviewers dig into most</sub> |
| 🔋&nbsp;8 | **Power & chassis** | Off USB, running freely on the desk on battery, without rebooting while it moves | 2S lithium battery, charger, 5 V buck converter, capacitors, switch, chassis | Power design, ADC, PCB layout<br><sub>My RF board design experience comes in handy</sub> |
| 🎬&nbsp;9 | **Docs & demo** | Whatever stage it's at, it can be shown and explained; an interviewer gets what was built within 2 minutes | | Explaining technical work clearly |

> [!TIP]
> **The order follows the [eight levels](../plan/README.en.md)**: module 1 → 2 → 3 → 4 → 5 and 6 → 7 → 8. Module 9 gets notes from day one.

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="3-software.en.md">← ③ How the software is split up</a> &nbsp;·&nbsp; <a href="README.en.md">📖 Guide</a> &nbsp;·&nbsp; <a href="../plan/README.en.md">🗺️ Roadmap →</a></sub></p>
