<p align="right"><a href="4-voice.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [🗺️ Roadmap](README.en.md) › Level 4</sub>

# Level 4 · Hear & Speak

<img src="../assets/home/roadmap/at-4.en.svg" alt="Roadmap: currently at Level 4, Hear & Speak" width="100%">

> 🎯 **When it's done**: hold the button and talk for 3 seconds; when you let go, it plays your voice back exactly. No network; it all happens on the board.

<img src="img/level-4.en.svg" alt="Level 4: uses the mic, amp and speaker; teaches only I2S, where sound is a long string of numbers sent one by one in time with a clock; when done, hold the button and talk, let go and it plays your voice back exactly" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★★ | [C Basics](../study/01-c-basics/README.en.md): arrays<br>[Advanced C](../study/02-c-advanced/README.en.md): pointers and arrays, `malloc`<br>[ESP32 Basics](../study/03-esp32-basics/README.en.md): I2S; polling vs. interrupts vs. DMA | 🎤 4 Audio |

<sub>No need to touch the mic and amp wiring; it stays [as wired for the Parts Check](../hardware/wiring/README.en.md).</sub>

## ✅ Checklist

**① Record**

- [ ] Read the mic over I2S and record 3 seconds into memory

**② Play**

- [ ] Write to the amp over I2S and play back those 3 seconds exactly, without stutter

**③ Hook up the button**

- [ ] Hold the button to record, release to play
- [ ] Mute the mic during playback so it doesn't hear itself

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 🎤 | The numbers printed on the serial console follow the sound: blow on the mic and they get bigger |
| 🔊 | What plays back is exactly what was just said, clear and at the right pitch |
| 🔘 | Hold to talk, release to play, ten times in a row without crashing |
| 📸 | Record a short clip and log it in that day's [journal](../journal/README.en.md) |

<details>
<summary>📐 <b>Quick math: how much memory 3 seconds of audio needs</b></summary>

| | |
| --- | --- |
| Samples per second | 16000 (the sample rate the Xiaozhi firmware records at; I'll follow it for now) |
| Size of one sample | 2 bytes (16-bit) |
| Total for 3 seconds | 16000 × 2 × 3 = 96 000 bytes, about 94 KB |
| Where it goes | PSRAM (8 MB); there's room even alongside the screen's frame buffer |

</details>

## ⚠️ Known pitfalls

| You might hit | What to do |
| --- | --- |
| Recorded values are tiny, or jump around randomly | The Xiaozhi firmware reads the mic in 32-bit slots, then shifts right by 12 bits to use as 16-bit. Compare with how it does it |
| Playback is off-pitch, too fast or too slow | The record and playback sample rates don't match; use 16000 Hz for both to start |
| The board reboots as soon as the speaker sounds | Most likely not enough USB power or a bad cable; turn the volume down first |

<details>
<summary>📎 <b>Where the numbers on this page come from</b></summary>

| What | Source |
| --- | --- |
| Recording sample rate 16000 Hz | `AUDIO_INPUT_SAMPLE_RATE` in the Xiaozhi firmware's [`config.h`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h) |
| 32-bit reads, right shift by 12 | Xiaozhi firmware [`no_audio_codec.cc`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/audio/codecs/no_audio_codec.cc) (version read on 2026-12-06) |

</details>

## 🪜 Step-by-step

_When I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="3-wheels.en.md">← Level 3 · Get Moving</a> &nbsp;·&nbsp; <a href="README.en.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="5-chat.en.md">Level 5 · Chat →</a></sub></p>
