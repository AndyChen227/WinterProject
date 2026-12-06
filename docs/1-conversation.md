<sub>[🏠 首页](../README.md) › [📖 图解](README.md) › ① 一次对话</sub>

# ① 一次对话是怎么发生的

<img src="img/how-it-talks.svg" alt="一次对话：你说话，小车录音发给电脑，电脑识别、思考、合成，小车开口、换表情、动起来" width="100%">

| 步骤 | 发生了什么 | 谁在干活 | 哪一站做出来 |
| :-: | --- | --- | :-: |
| **①** | 你按住按键说话<br><sub>以后改成喊一声名字就醒</sub> | 🎤 麦克风 | [L3](../plan/L3-voice.md)<br><sub>唤醒词 L5</sub> |
| **②** | 录音通过 Wi-Fi 发给电脑 | 🧠 ESP32-S3 | [L3](../plan/L3-voice.md) |
| **③** | 电脑把声音变成文字，大模型想好回答，再变回声音<br><sub>大模型还能决定让小车做什么动作</sub> | ☁️ 电脑上的 [AI 服务](../server) | [L3](../plan/L3-voice.md)<br><sub>动作指令 L4</sub> |
| **④** | 喇叭播出回答，屏幕换表情，轮子动起来 | 🔊 喇叭 · 🖥️ 屏幕 · 🛞 电机 | [L3](../plan/L3-voice.md) – [L4](../plan/L4-drive.md) |

## ⏱️ 最关心的一个数：延迟

> 从你说完到它开口，这段时间叫**端到端延迟**。越短，越像真的在聊天。

| 怎么对付它 | 哪一站 |
| --- | :-: |
| 先量出来：记录每一步花了多久 | L3 |
| 流式识别和流式合成：边说边回 | L5 |
| Opus 压缩：传得更少 | L5 |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="README.md">← 📖 图解</a> &nbsp;·&nbsp; <a href="2-hardware.md">② 身体里有什么 →</a></sub></p>
