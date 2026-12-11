<p align="right"><a href="1-conversation.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [📖 图解](README.zh.md) › ① 一次对话</sub>

# ① 一次对话是怎么发生的

<img src="img/how-it-talks.svg" alt="一次对话：你说话，小车录音发给电脑，电脑识别、思考、合成，小车开口、换表情、动起来" width="100%">

| 步骤 | 发生了什么 | 谁在干活 | 第几关做出来 |
| :-: | --- | --- | :-: |
| **①** | 你按住按键说话<br><sub>以后改成喊一声名字就醒</sub> | 🎤 麦克风 | [4 · 会听会说](../plan/4-voice.zh.md)<br><sub>唤醒词在第 8 关</sub> |
| **②** | 录音通过 Wi-Fi 发给电脑 | 🧠 ESP32-S3 | [5 · 会聊天](../plan/5-chat.zh.md) |
| **③** | 电脑把声音变成文字，大模型想好回答，再变回声音<br><sub>大模型还能决定让小车做什么动作</sub> | ☁️ 电脑上的 [AI 服务](../server/README.zh.md) | [5 · 会聊天](../plan/5-chat.zh.md)<br><sub>动作指令在第 6 关</sub> |
| **④** | 喇叭播出回答，屏幕换表情，轮子动起来 | 🔊 喇叭 · 🖥️ 屏幕 · 🛞 电机 | [5 · 会聊天](../plan/5-chat.zh.md)<br>[6 · 听指挥](../plan/6-command.zh.md) |

## ⏱️ 最关心的一个数：延迟

> 从你说完到它开口，这段时间叫**端到端延迟**。越短，越像真的在聊天。

| 怎么对付它 | 第几关 |
| --- | :-: |
| 先量出来：记录每一步花了多久 | 5 |
| 流式识别和流式合成：边说边回 | 8 |
| Opus 压缩：传得更少 | 8 |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="README.zh.md">← 📖 图解</a> &nbsp;·&nbsp; <a href="2-hardware.zh.md">② 身体里有什么 →</a></sub></p>
