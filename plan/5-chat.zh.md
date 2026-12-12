<p align="right"><a href="5-chat.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 5 关</sub>

# 第 5 关 · 会聊天

<img src="../assets/home/roadmap/at-5.svg" alt="路线图：现在在第 5 关「会聊天」" width="100%">

> 🎯 **做完之后**：按住按键说一句话，它用声音回答你。回答是电脑上的 Python 服务算出来的：语音识别 → DeepSeek / Claude → 语音合成。

<img src="img/level-5.svg" alt="第 5 关：用到板上的 Wi-Fi、你的电脑、大模型 API；只学 Wi-Fi 和 WebSocket，小车和电脑之间一条不挂断的线；做完按住按键说一句话，它用声音回答你" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★★ | [ESP32 入门](../study/03-esp32-basics/README.zh.md)：Wi-Fi、NVS<br>Python：电脑这一半用它写 | 📡 5 网络与通信<br>🧠 6 AI 大脑 |

<sub>整条路长什么样 → [① 一次对话是怎么发生的](../docs/1-conversation.zh.md) ｜ 电脑上的程序放哪 → [☁️ server/](../server/README.zh.md)</sub>

## ✅ 清单

> 顺序：先让小车和电脑互相传声音（不接 AI），通了再接 AI，最后测一次延迟。

**① 连上网**

- [ ] 连 Wi-Fi，断线自动重连
- [ ] WebSocket 客户端：上传音频、接收音频

**② 小车和电脑互相传声音**

- [ ] 录 3 秒传到电脑存成 WAV，听得清
- [ ] 播放电脑传来的音频，不卡顿
- [ ] 采样率和服务端对齐（参考别人踩过的 22050 / 16000 Hz 坑）

**③ 电脑上接 AI**

- [ ] 最小版本：收到音频 → 语音识别 → DeepSeek / Claude → edge-tts → 回传音频
- [ ] 宠物人设的 system prompt（性格、说话风格、回答要短）

**④ 串起来**

- [ ] 按键说话：按住录音，松开发送
- [ ] 记录每一步耗时，算出端到端延迟

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🎧 | 电脑上那段 3 秒的 WAV，听得清你说了什么 |
| 💬 | 按住按键说一句话，松开后它用声音回答 |
| ⏱️ | 首页成绩单里填上了「说话到开始回复」是几秒 |
| 📸 | 录一段对话，记进当天的[记录](../journal/README.zh.md) |

> [!IMPORTANT]
> **这一关快做完时，下第二批元件的单**（轮子、电池、降压模块……），[第 7 关](7-drive.zh.md)一开始就要用。清单在 [🛒 采购清单](../bom/README.zh.md#batch2)。

## ⚠️ 先知道这几个坑

| 可能遇到 | 怎么办 |
| --- | --- |
| 声音变调、变快或变慢 | 小车和电脑的采样率没对上。小智固件用的是录音 16000 Hz、播放 24000 Hz，可以当参考 |
| 它听到自己说的话，开始自问自答 | 播放的时候把麦克风关掉 |
| API key 不小心传上了 GitHub | key 只放在 `server/.env` 里，这个文件已经在 `.gitignore` 里 |
| 小车连不上电脑 | 两边要连同一个 Wi-Fi。**推测，没实测**：学校和公寓的网可能不让设备互相访问，可以先用手机热点 |

## 🪜 详细步骤

_开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="4-voice.zh.md">← 第 4 关 · 会听会说</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="6-command.zh.md">第 6 关 · 听指挥 →</a></sub></p>
