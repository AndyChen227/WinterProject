<!-- plan/ — Build roadmap: eight levels, one page each -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › 🗺️ Roadmap</sub>

<img src="img/cover.en.svg" alt="Roadmap plan/: eight levels, one page each, check items off as you go" width="100%">

> From "the light turns on" to "it's like a pet", split into eight levels, one page each. **Check off each item when it's done. Once a page is fully checked, move the [roadmap on Home](../README.en.md#now) forward one step.**

<img src="img/stairs.en.svg" alt="The eight-level staircase: Light Up, Get a Face, Get Moving, Hear & Speak, Chat, Follow Orders, Hit the Road, Be a Pet; each level teaches only one new thing" width="100%">

| Level | Name | When it's done you'll see | The one new thing | Difficulty |
| :-: | --- | --- | --- | :-: |
| 1 | [**Light Up**](1-light.en.md) | Press the button and the light changes color; text it prints shows up on the computer | GPIO | ★ |
| 🔍 | [**Parts Check**](1.5-checkout.en.md)<br><sub>Checkpoint</sub> | Flash the ready-made Xiaozhi firmware; the mic, speaker and screen all work | Nothing new, and no code to write | — |
| 2 | [**Get a Face**](2-face.en.md) | A face on the screen that changes expressions and blinks | SPI, plus an off-the-shelf graphics library | ★★ |
| 3 | [**Get Moving**](3-wheels.en.md) | One command and the motors turn: forward, backward, spin, and stop on their own when time's up | PWM | ★★ |
| 4 | [**Hear & Speak**](4-voice.en.md) | Record 3 seconds of your voice and play it back exactly | I2S, plus arrays and buffers | ★★★ |
| 5 | [**Chat**](5-chat.en.md) | Hold the button, say something, and it answers out loud<br><sub>Answers come from DeepSeek / Claude</sub> | Wi-Fi, plus a Python service on the computer | ★★★ |
| 6 | [**Follow Orders**](6-command.en.md) | Say "spin around" and it spins; its expression changes as it talks | FreeRTOS multitasking | ★★★★ |
| 7 | [**Hit the Road**](7-drive.en.md) | Unplugged, it drives around the desk without rebooting, and stops by itself if the network drops | Power | ★★★ |
| 8 | [**Be a Pet**](8-pet.en.md)<br><sub>pick and choose</sub> | Wakes when you call its name, zones out when ignored, reacts to head pats, handles hard questions well | One new thing per item | ★★★&nbsp;+ |

## 📏 Three rules

| 1️⃣ One new thing per level | 2️⃣ Results you can see and hear | 3️⃣ Only detail the current level |
| :-: | :-: | :-: |
| Don't start the next level until the last one is solid | Film it and log it in [`journal/`](../journal/README.en.md) | Later levels get their step-by-step once I reach them |

> [!TIP]
> **Why this order**: first get each part working on its own on a breadboard (Levels 1–6), and only once all the software works, put it on the car body (Level 7). Successful open-source projects (Xiaozhi AI xiaozhi-esp32, ESP-SparkBot, aibot, esp32-s3-ai-robot, etc.) all went this way; my research is in [this document](https://claude.ai/artifact/2MzYh5NDjD8tnHYwonAe8V).
>
> **Why the light comes before the Parts Check**: Level 1 needs just one main board and a cable, so I can start the day the board arrives. The Parts Check has to wait until the mic, amp and screen arrive and their pin headers are soldered on.

<sub>Which of the [nine modules](../docs/4-modules.en.md) each level belongs to is shown in the small table at the top of its page.</sub>

<a id="show"></a>

## 🎬 All along the way: explain it clearly

<img src="../assets/stickers/go.en.svg" alt="Let's go!" width="120" align="right">

This is module 9, "Docs & Demo". It doesn't belong to any level; I do it as I go, from day one:

- [ ] A pitfall note for each finished module ([`journal/pitfalls/`](../journal/pitfalls/README.en.md)): what went wrong, how I tracked it down, how I fixed it
- [ ] System block diagram and wiring diagrams ([`hardware/`](../hardware/README.en.md))
- [ ] Measured data: conversation latency, peak current, battery life, frame rate
- [ ] Demo video (uploaded to Bilibili / YouTube, link on the Home Scorecard)
- [ ] Fill in the data on the [Home "Scorecard"](../README.en.md#results)
- [ ] A project entry for my résumé, in both Chinese and English

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.en.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="1-light.en.md">Level 1 · Light Up →</a></sub></p>
