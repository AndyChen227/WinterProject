<!-- firmware/ — Code that runs on the car (C + FreeRTOS) -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › 💾 Firmware</sub>

<img src="img/cover.en.svg" alt="Firmware firmware/: the program on the car, C + FreeRTOS" width="100%">

| 📍 Now | 🚩 Starts at | 📖 Big picture |
| :-: | :-: | :-: |
| Not started | [Level 1](../plan/1-light.en.md) creates the ESP-IDF project here | [③ How the software splits the work](../docs/3-software.en.md) |

## 📁 Planned layout

<sub>Can be adjusted when the project is created in Level 1. Rule: one folder per module; `main/` only starts them up.</sub>

```
firmware/
├── CMakeLists.txt        # Project entry point
├── sdkconfig.defaults    # Default config, e.g. enabling PSRAM
├── main/                 # app_main: starts each module
└── components/
    ├── face/             # 😊 Expression display
    ├── motion/           # 🛞 Motion control
    ├── audio/            # 🎤 Audio
    ├── net/              # 📡 Networking
    └── pet/              # 🧩 State machine and pet behavior
```

| Folder | What it provides | Level |
| --- | --- | :-: |
| 😊 `face/` | `set_emotion(name)` | [2 · Get a Face](../plan/2-face.en.md) |
| 🛞 `motion/` | `move(direction, duration_ms)`, `spin(turns)` | [3 · Get Moving](../plan/3-wheels.en.md) |
| 🎤 `audio/` | Record, play back | [4 · Hear & Speak](../plan/4-voice.en.md) |
| 📡 `net/` | Wi-Fi, WebSocket send/receive | [5 · Chat](../plan/5-chat.en.md)<br>[6 · Follow Orders](../plan/6-command.en.md) |
| 🧩 `pet/` | Whole-car state machine, safety protection | [6 · Follow Orders](../plan/6-command.en.md)<br>[7 · Hit the Road](../plan/7-drive.en.md) |

> [!NOTE]
> **Keep practice and real code apart**: small experiments for learning a peripheral go in [`study/03-esp32-basics/code/`](../study/03-esp32-basics/README.en.md); only code the car actually runs goes here.

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.en.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="../server/README.en.md">☁️ AI Service →</a></sub></p>
