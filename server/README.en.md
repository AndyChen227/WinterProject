<!-- server/ — AI service on the PC: speech, LLM, voice -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › ☁️ AI Service</sub>

<img src="img/cover.en.svg" alt="AI Service server/: the AI service on the computer, in Python" width="100%">

| 📍 Now | 🚩 Starts at | 📖 Big picture |
| :-: | :-: | :-: |
| Not started | [Level 5](../plan/5-chat.en.md) writes a minimal version | [③ How the software splits the work](../docs/3-software.en.md) |

## 🔄 What it does

| 🎤 Voice from the car | → | 📝 Speech recognition (ASR) | → | 🧠 Large language model (LLM)<br><sub>DeepSeek / Claude</sub> | → | 🔊 Text-to-speech (TTS)<br><sub>edge-tts</sub> | → | 🐱 Reply and action commands<br>sent back to the car |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |

## 📁 Planned layout

<sub>Can be adjusted when writing starts in Level 5.</sub>

```
server/
├── requirements.txt    # Python packages to install
├── .env.example        # Template for API keys
├── main.py             # WebSocket entry point
└── pipeline/
    ├── asr.py          # Speech recognition
    ├── llm.py          # LLM + pet persona
    ├── tts.py          # Text-to-speech
    └── tools.py        # move / spin / set_emotion
```

> [!WARNING]
> **API keys never go in the repo**. The real keys live in `server/.env`, which is already in `.gitignore`; the repo only holds `.env.example`, with no keys in it.

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../firmware/README.en.md">← 💾 Firmware</a> &nbsp;·&nbsp; <a href="../README.en.md">🏠 Home</a></sub></p>
