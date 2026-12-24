<p align="right"><a href="8-pet.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 8 关</sub>

# 第 8 关 · 像宠物（挑着做）

<img src="../assets/home/roadmap/at-8.svg" alt="路线图：现在在第 8 关「像宠物」" width="100%">

> 🎯 **做完之后**：它越来越像一只宠物，不像一台遥控车。这一关没有「全做完」，挑喜欢的做。

<img src="img/level-8.svg" alt="第 8 关：用到可选的陀螺仪、测距、触摸传感器；没有必做题，喜欢哪条做哪条；做完喊名字就醒，摸头有反应，没人理它会自己发呆" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★★&nbsp;起 | 做哪条，学哪条：编码器计数（PCNT）、PID、唤醒词、画 PCB | 九个模块都会碰到 |

<sub>要用的元件 → [✨ 可选传感器](../bom/README.zh.md#optional)，还有电机上自带的编码器</sub>

## ✅ 清单

<sub>做哪条，勾哪条。</sub>

**😊 更像活的**

- [ ] 角色形象和更多动画，存在 Flash 里（形象和 24 个表情的动画已经画好，在 [`assets/characters/`](../assets/characters/README.zh.md)）
- [ ] 本地宠物行为：没人理它时会发呆、眨眼、偶尔动一下，断网也有反应
- [ ] 传感器反应：被拿起来（IMU）、前面有障碍（测距）、摸头（触摸）

**🎤 聊得更顺**

- [ ] 离线唤醒词（ESP-SR WakeNet）
- [ ] 流式识别和流式合成，边说边回，降延迟
- [ ] Opus 编解码，减少传输量
- [ ] 短期记忆：记得刚才聊过什么

<a id="hard"></a>

**🧠 难题也答得好**

- [ ] 难题答长一点：闲聊保持短；遇到难题可以多说几句，开口前先说一句「让我想想」
- [ ] 快慢两个模型：闲聊用快的，难题换强的

<img src="../docs/img/smart-answers.svg" alt="难题怎么答：闲聊用快的模型、回答短；难题换强的模型、可以多说几句，并且先说一句让我想想" width="100%">

**🛞 走得更准**

- [ ] 读编码器测转速，PID 闭环，让两个轮子同速、转一圈就是 360°

**🔧 更好用**

- [ ] （可选）手机配网，不用把 Wi-Fi 密码写死在代码里
- [ ] 把电源和接线做成自己的 PCB，替掉面包板

## 🪜 详细步骤

_做哪一条，就在这里补哪一条。_

<img src="../assets/stickers/done.svg" alt="搞定啦" width="130" align="right">

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="7-drive.zh.md">← 第 7 关 · 下地跑</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="../README.zh.md">🏠 首页</a></sub></p>
