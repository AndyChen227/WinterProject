<p align="right"><a href="3-software.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [📖 Guide](README.en.md) › ③ How the software is split up</sub>

# ③ How the software is split up

<img src="img/software.en.svg" alt="How the software is split up: four FreeRTOS tasks on the car pass messages through queues; the computer does speech recognition, the LLM, and TTS; the two talk over WebSocket" width="100%">

> [!NOTE]
> This is the **planned structure**; it becomes real in [Level 6](../plan/6-command.en.md). Until then, each module is first made to work on its own.

## 🚗 On the car: four tasks

| Task | What it does | From module |
| --- | --- | :-: |
| 🎤 Audio | Records and plays sound; mutes the mic during playback so it doesn't hear itself | 4 |
| 📡 Network | Connects to Wi-Fi and reconnects automatically if dropped; sends and receives messages with the computer | 5 |
| 😊 Display | Switches faces, plays animations | 2 |
| 🛞 Motors | Takes commands from the move queue and runs them; each move stops when its time is up | 3 |

<sub>Tasks don't call each other directly; they pass messages through **queues**. How priorities are set, and why, will be written here in Level 6.</sub>

## 🔁 Whole-car state machine

| State | What the car is doing | When it moves on |
| :-: | --- | --- |
| Idle | Waiting for you to call it | You press the button |
| Listening | Recording | You release the button |
| Thinking | Waiting for the computer's reply | The reply comes back |
| Talking / Moving | Playing the reply, doing the moves | Done, back to Idle |

<sub>Each state gets its own face; the faces in the picture are just placeholders. The transitions are written for push-to-talk and will change once a wake word is added.</sub>

## ☁️ On the computer: three steps, plus a few tools

| Step | What it does |
| --- | --- |
| Speech recognition (ASR) | Voice → text |
| LLM | DeepSeek / Claude, with a pet persona: personality, speaking style, short replies |
| Text-to-speech (TTS) | Text → voice (edge-tts) |

Besides talking, the LLM can also "call tools" to make the car move:

| Tool | What it does |
| --- | --- |
| `move(direction, duration_ms)` | Move in one direction for a set time |
| `spin(turns)` | Spin in place a number of times |
| `set_emotion(name)` | Switch to a different face |

<a id="hard"></a>

## 🤔 Handling hard questions

<img src="img/smart-answers.en.svg" alt="Handling hard questions: small talk uses a fast model with short replies; hard questions switch to a stronger model that can say a bit more, and it first says something like let me think" width="100%">

<sub>Replies are normally short; that's what makes it feel like a pet. Hard questions get a different kind of answer. This is planned for [Level 8](../plan/8-pet.en.md#hard); how to tell if a question is hard and which two models to use will be decided then.</sub>

## 📡 How the two sides talk

One always-open WebSocket connection carries four kinds of messages:

| Message | What it's for |
| --- | --- |
| Audio frames | Your recording goes up; the synthesized reply comes down |
| Text | TBD |
| Move commands (JSON) | The computer tells the car what to do, e.g. `{"direction": "forward"}` |
| Heartbeat | Both sides regularly check in to say "still here" |

<sub>The exact format of each message will be added here when the protocol is defined in Level 6.</sub>

## 🛡️ Three safety nets

| | Guards against |
| --- | --- |
| ⏲️ Move time limits | Every move has a duration and stops automatically when time's up, so it never charges off forever |
| 📴 Stop on disconnect | Stops if heartbeats stop arriving |
| 🐶 Watchdog | Automatically reboots if the program freezes |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="2-hardware.en.md">← ② What's inside</a> &nbsp;·&nbsp; <a href="README.en.md">📖 Guide</a> &nbsp;·&nbsp; <a href="4-modules.en.md">④ Nine modules →</a></sub></p>
