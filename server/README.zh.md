<!-- server/ — AI service on the PC: speech, LLM, voice -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › ☁️ 服务端</sub>

<img src="img/cover.svg" alt="服务端 server/：电脑上的 AI 服务，Python" width="100%">

| 📍 现在 | 🚩 什么时候开始 | 📖 整体结构 |
| :-: | :-: | :-: |
| 还没开始 | [第 5 关](../plan/5-chat.zh.md)写最小版本 | [③ 程序怎么分工](../docs/3-software.zh.md) |

## 🔄 它做的事

| 🎤 小车传来的语音 | → | 📝 语音识别 | → | 🧠 大模型<br><sub>DeepSeek / Claude</sub> | → | 🔊 语音合成<br><sub>edge-tts</sub> | → | 🐱 回答和动作指令<br>发回小车 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |

## 📁 打算长这样

<sub>第 5 关开始写时可以再调。</sub>

```
server/
├── requirements.txt    # 要装的 Python 包
├── .env.example        # API key 的模板
├── main.py             # WebSocket 入口
└── pipeline/
    ├── asr.py          # 语音识别
    ├── llm.py          # 大模型 + 宠物人设
    ├── tts.py          # 语音合成
    └── tools.py        # move / spin / set_emotion
```

> [!WARNING]
> **API key 不进仓库**。真正的 key 写在 `server/.env` 里，这个文件名已经加进 `.gitignore`；仓库里只放不含 key 的 `.env.example`。

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../firmware/README.zh.md">← 💾 固件</a> &nbsp;·&nbsp; <a href="../README.zh.md">🏠 首页</a></sub></p>
