<!-- firmware/ — Code that runs on the car (C + FreeRTOS) -->

<sub>[🏠 首页](../README.md) › 💾 固件</sub>

<img src="img/cover.svg" alt="固件 firmware/：小车上的程序，C + FreeRTOS" width="100%">

| 📍 现在 | 🚩 什么时候开始 | 📖 整体结构 |
| :-: | :-: | :-: |
| 还没开始 | [L1](../plan/L1-bringup.md) 在这里建 ESP-IDF 工程 | [③ 程序怎么分工](../docs/3-software.md) |

## 📁 打算长这样

<sub>L1 建工程时可以再调。原则：一个模块一个文件夹，`main/` 里只负责把它们启动起来。</sub>

```
firmware/
├── CMakeLists.txt        # 工程入口
├── sdkconfig.defaults    # 默认配置，比如打开 PSRAM
├── main/                 # app_main：启动各个模块
└── components/
    ├── face/             # 😊 表情显示
    ├── motion/           # 🛞 运动控制
    ├── audio/            # 🎤 音频
    ├── net/              # 📡 网络通信
    └── pet/              # 🧩 状态机和宠物行为
```

| 文件夹 | 对外提供什么 | 哪一站做 |
| --- | --- | :-: |
| 😊 `face/` | `set_emotion(name)` | [L2](../plan/L2-face-wheels.md) |
| 🛞 `motion/` | `move(direction, duration_ms)`、`spin(turns)` | [L2](../plan/L2-face-wheels.md) |
| 🎤 `audio/` | 录音、播放 | [L3](../plan/L3-voice.md) |
| 📡 `net/` | Wi-Fi、WebSocket 收发 | [L3](../plan/L3-voice.md) – [L4](../plan/L4-drive.md) |
| 🧩 `pet/` | 整机状态机、安全保护 | [L4](../plan/L4-drive.md) |

> [!NOTE]
> **练习和正式程序分开放**：为了学某个外设写的小实验，放 [`study/03-esp32-basics/code/`](../study/03-esp32-basics)；小车真正要跑的程序，才放这里。

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="../server">☁️ 服务端 →</a></sub></p>
