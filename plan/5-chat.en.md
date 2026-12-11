<p align="right"><a href="5-chat.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [🗺️ Roadmap](README.en.md) › Level 5</sub>

# Level 5 · Chat

<img src="../assets/home/roadmap/at-5.en.svg" alt="Roadmap: currently at Level 5, Chat" width="100%">

> 🎯 **When it's done**: hold the button, say something, and it answers out loud. The answer is worked out by a Python service on the computer: speech recognition (ASR) → DeepSeek / Claude → text-to-speech (TTS).

<img src="img/level-5.en.svg" alt="Level 5: uses the board's Wi-Fi, your computer, and a large language model (LLM) API; teaches only Wi-Fi and WebSocket, a line between the car and the computer that never hangs up; when done, hold the button, say something, and it answers out loud" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★★ | [ESP32 Basics](../study/03-esp32-basics/README.en.md): Wi-Fi, NVS<br>Python: the computer half is written in it | 📡 5 Networking & communication<br>🧠 6 AI brain |

<sub>What the whole path looks like → [① How one conversation happens](../docs/1-conversation.en.md) ｜ Where the computer program goes → [☁️ server/](../server/README.en.md)</sub>

## ✅ Checklist

> Order: first get the car and the computer sending audio to each other (no AI), then hook up the AI once that works, and finally measure the latency.

**① Get online**

- [ ] Connect to Wi-Fi, reconnect automatically when dropped
- [ ] WebSocket client: upload audio, receive audio

**② Car and computer send audio to each other**

- [ ] Record 3 seconds, send to the computer, save as WAV, and it's clear
- [ ] Play audio sent from the computer without stutter
- [ ] Match the sample rate with the server (see the 22050 / 16000 Hz pitfall others have hit)

**③ Hook up the AI on the computer**

- [ ] Minimal version: receive audio → speech recognition → DeepSeek / Claude → edge-tts → send audio back
- [ ] A pet-persona system prompt (personality, speaking style, short answers)

**④ Tie it together**

- [ ] Push-to-talk: hold to record, release to send
- [ ] Log the time of each step and work out the end-to-end latency

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 🎧 | In the 3-second WAV on the computer, you can clearly hear what was said |
| 💬 | Hold the button and say something; after letting go it answers out loud |
| ⏱️ | The Home Scorecard has the "speech to start of reply" time in seconds filled in |
| 📸 | Record a conversation and log it in that day's [journal](../journal/README.en.md) |

> [!IMPORTANT]
> **When this level is nearly done, order the second batch of parts** (wheels, battery, buck converter…); [Level 7](7-drive.en.md) needs them right from the start. The list is in [🛒 Parts list](../bom/README.en.md#batch2).

## ⚠️ Known pitfalls

| You might hit | What to do |
| --- | --- |
| Audio is off-pitch, too fast or too slow | The car and computer sample rates don't match. The Xiaozhi firmware records at 16000 Hz and plays at 24000 Hz, which is a useful reference |
| It hears itself talking and starts a conversation with itself | Turn the mic off during playback |
| API key accidentally pushed to GitHub | Keep the key only in `server/.env`; that file is already in `.gitignore` |
| The car can't connect to the computer | Both need to be on the same Wi-Fi. **My guess, not measured**: school and apartment networks may block devices from talking to each other; try a phone hotspot first |

## 🪜 Step-by-step

_When I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="4-voice.en.md">← Level 4 · Hear & Speak</a> &nbsp;·&nbsp; <a href="README.en.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="6-command.en.md">Level 6 · Follow Orders →</a></sub></p>
