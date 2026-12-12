<!-- firmware/ — Code that runs on the car (C + FreeRTOS) -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › 💾 固件</sub>

<img src="img/cover.svg" alt="固件 firmware/：小车上的程序，C + FreeRTOS" width="100%">

| 📍 现在 | 🚩 什么时候开始 | 📖 整体结构 |
| :-: | :-: | :-: |
| 还没开始 | [第 1 关](../plan/1-light.zh.md)在这里建 ESP-IDF 工程 | [③ 程序怎么分工](../docs/3-software.zh.md) |

## 📁 打算长这样

<sub>第 1 关建工程时可以再调。原则：一个模块一个文件夹，`main/` 里只负责把它们启动起来。</sub>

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

| 文件夹 | 对外提供什么 | 第几关做 |
| --- | --- | :-: |
| 😊 `face/` | `set_emotion(name)` | [2 · 有脸](../plan/2-face.zh.md) |
| 🛞 `motion/` | `move(direction, duration_ms)`、`spin(turns)` | [3 · 会动](../plan/3-wheels.zh.md) |
| 🎤 `audio/` | 录音、播放 | [4 · 会听会说](../plan/4-voice.zh.md) |
| 📡 `net/` | Wi-Fi、WebSocket 收发 | [5 · 会聊天](../plan/5-chat.zh.md)<br>[6 · 听指挥](../plan/6-command.zh.md) |
| 🧩 `pet/` | 整机状态机、安全保护 | [6 · 听指挥](../plan/6-command.zh.md)<br>[7 · 下地跑](../plan/7-drive.zh.md) |

> [!NOTE]
> **练习和正式程序分开放**：为了学某个外设写的小实验，放 [`study/03-esp32-basics/code/`](../study/03-esp32-basics/README.zh.md)；小车真正要跑的程序，才放这里。

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="../server/README.zh.md">☁️ 服务端 →</a></sub></p>
