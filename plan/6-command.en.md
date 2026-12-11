<p align="right"><a href="6-command.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [🗺️ Roadmap](README.en.md) › Level 6</sub>

# Level 6 · Follow Orders

<img src="../assets/home/roadmap/at-6.en.svg" alt="Roadmap: currently at Level 6, Follow Orders" width="100%">

> 🎯 **When it's done**: say "spin around" or "go forward" and the motors do it; its expression is different while listening, thinking and talking. It's still on the breadboard at this point; it becomes a car in the next level.

<img src="img/level-6.en.svg" alt="Level 6: no new parts, just tie together the face, motors, ears and brain from the first five levels; teaches only FreeRTOS multitasking, doing several things at once; when done, say spin around and it spins, and its expression changes as it talks" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★★★ | [FreeRTOS](../study/04-freertos/README.en.md): tasks, queues, priorities<br>[Advanced C](../study/02-c-advanced/README.en.md): function pointers, callbacks | 🧠 6 AI brain<br>📡 5 Networking & communication<br>🧩 7 System integration |

<sub>The overall structure this level builds → [③ How the software splits the work](../docs/3-software.en.md)</sub>

## ✅ Checklist

**① Let the LLM give commands**

- [ ] Function calling: define tools like `move`, `spin`, `set_emotion`, and let the LLM decide when to call them

**② Decide how the car and computer talk**

- [ ] Define a simple protocol: formats for audio frames, text, action commands (JSON), and heartbeat

**③ Split the program into tasks**

- [ ] Split into FreeRTOS tasks for audio, network, display and motors; set priorities and write down why
- [ ] Pass messages between tasks with queues (e.g. server action command → the motor task's action queue)

**④ One state for the whole car**

- [ ] Whole-car state machine: idle → listening → thinking → talking / moving → idle, each state with its own expression

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 🗣️ | Say "spin around" and the two motors turn opposite ways; say "go forward" and they turn forward together, stopping on their own when time's up |
| 😊 | The expression on screen changes while it listens, thinks and talks |
| 🔁 | It can talk and run the motors at the same time without the audio stuttering |
| 🏆 | The supported moves are filled in on the [Home Scorecard](../README.en.md#results) |
| 📸 | Record a clip and log it in that day's [journal](../journal/README.en.md) |

## ⚠️ Known pitfalls

<sub>This level is still far off; the following are guesses, to be revised once I get there.</sub>

| You might hit | What to do |
| --- | --- |
| Audio stutters when it moves while playing sound | Check whether the audio task's priority is too low |
| Crashes after a while, log mentions a stack overflow | That task's stack is too small; make it bigger and try again |
| It moves without being told to | Write "when to use this" for each tool into the tool description and the system prompt |

## 🪜 Step-by-step

_When I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="5-chat.en.md">← Level 5 · Chat</a> &nbsp;·&nbsp; <a href="README.en.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="7-drive.en.md">Level 7 · Hit the Road →</a></sub></p>
