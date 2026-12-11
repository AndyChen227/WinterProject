<p align="right"><a href="1-conversation.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [📖 Guide](README.en.md) › ① One conversation</sub>

# ① How one conversation happens

<img src="img/how-it-talks.en.svg" alt="One conversation: you speak, the car records and sends it to the computer, the computer recognizes, thinks, and synthesizes speech, then the car talks, changes its face, and moves" width="100%">

| Step | What happens | Who does the work | Built in level |
| :-: | --- | --- | :-: |
| **①** | You hold the button and talk<br><sub>Later: just call its name to wake it up</sub> | 🎤 Microphone | [4 · Hear & Speak](../plan/4-voice.en.md)<br><sub>Wake word comes in Level 8</sub> |
| **②** | The recording goes to the computer over Wi-Fi | 🧠 ESP32-S3 | [5 · Chat](../plan/5-chat.en.md) |
| **③** | The computer turns the voice into text, the LLM comes up with a reply, and it's turned back into speech<br><sub>The LLM can also decide what move the car makes</sub> | ☁️ The [AI Service](../server/README.en.md) on the computer | [5 · Chat](../plan/5-chat.en.md)<br><sub>Move commands come in Level 6</sub> |
| **④** | The speaker plays the reply, the screen changes face, the wheels start moving | 🔊 Speaker · 🖥️ Screen · 🛞 Motors | [5 · Chat](../plan/5-chat.en.md)<br>[6 · Follow Orders](../plan/6-command.en.md) |

## ⏱️ The number that matters most: latency

> The time from when you stop talking to when it starts answering is the **end-to-end latency**. The shorter it is, the more it feels like a real conversation.

| How to tackle it | Level |
| --- | :-: |
| Measure it first: log how long each step takes | 5 |
| Streaming speech recognition and streaming TTS: reply while still processing | 8 |
| Opus compression: send less data | 8 |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="README.en.md">← 📖 Guide</a> &nbsp;·&nbsp; <a href="2-hardware.en.md">② What's inside →</a></sub></p>
