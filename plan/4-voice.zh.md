<p align="right"><a href="4-voice.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 4 关</sub>

# 第 4 关 · 会听会说

<img src="../assets/home/roadmap/at-4.svg" alt="路线图：现在在第 4 关「会听会说」" width="100%">

> 🎯 **做完之后**：按住按键说 3 秒，松开后它把你的声音原样播出来。不联网，全在板子上完成。

<img src="img/level-4.svg" alt="第 4 关：用到麦克风、功放、喇叭；只学 I2S，声音是一长串数字，按节拍一个个传；做完按住按键说话，松开后它把你的声音原样播出来" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★★ | [C 入门](../study/01-c-basics/README.zh.md)：数组<br>[C 进阶](../study/02-c-advanced/README.zh.md)：指针和数组、`malloc`<br>[ESP32 入门](../study/03-esp32-basics/README.zh.md)：I2S，轮询、中断、DMA 的区别 | 🎤 4 音频 |

<sub>麦克风和功放的线不用动，还是[验货时的接法](../hardware/wiring/README.zh.md)。</sub>

## ✅ 清单

**① 录**

- [ ] I2S 读麦克风，录 3 秒存进内存

**② 播**

- [ ] I2S 写功放，把刚录的 3 秒原样播出来，不卡顿

**③ 接上按键**

- [ ] 按住按键录音，松开播放
- [ ] 播放时关麦，避免听到自己说话

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🎤 | 串口里打印的数字跟着声音变：对着麦克风吹口气，数字变大 |
| 🔊 | 播出来的就是刚说的那句话，听得清，不变调 |
| 🔘 | 按住说、松开播，连着玩十次不死机 |
| 📸 | 录一小段，记进当天的[记录](../journal/README.zh.md) |

<details>
<summary>📐 <b>算一算：3 秒录音要多少内存</b></summary>

| | |
| --- | --- |
| 一秒采多少次 | 16000 次（小智固件录音用的采样率，先照它来） |
| 一次多大 | 2 字节（16 位） |
| 3 秒一共 | 16000 × 2 × 3 = 96 000 字节，约 94 KB |
| 放哪 | PSRAM（8 MB），和屏幕的帧缓存放一起也够 |

</details>

## ⚠️ 先知道这几个坑

| 可能遇到 | 怎么办 |
| --- | --- |
| 录到的数很小，或者乱跳 | 小智固件是按 32 位一格读麦克风，再右移 12 位当 16 位用。照着它的写法对一下 |
| 播出来变调，变快或变慢 | 录和播的采样率没对上，先都用 16000 Hz |
| 喇叭一响，板子就重启 | 多半是 USB 供电不够或线不好，先把音量调小 |

<details>
<summary>📎 <b>这一页的数是从哪来的</b></summary>

| 内容 | 来源 |
| --- | --- |
| 录音采样率 16000 Hz | 小智固件 [`config.h`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h) 里的 `AUDIO_INPUT_SAMPLE_RATE` |
| 32 位读入、右移 12 位 | 小智固件 [`no_audio_codec.cc`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/audio/codecs/no_audio_codec.cc)（2026-12-06 读的版本） |

</details>

## 🪜 详细步骤

_开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="3-wheels.zh.md">← 第 3 关 · 会动</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="5-chat.zh.md">第 5 关 · 会聊天 →</a></sub></p>
