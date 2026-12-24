<p align="right"><a href="8-pet.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › [🗺️ Roadmap](README.md) › Level 8</sub>

# Level 8 · Be a Pet (pick and choose)

<img src="../assets/home/roadmap/at-8.en.svg" alt="Roadmap: currently at Level 8, Be a Pet" width="100%">

> 🎯 **When it's done**: it feels more and more like a pet and less like a remote-control car. This level has no "all done"; pick the items you like.

<img src="img/level-8.en.svg" alt="Level 8: uses the optional gyroscope, distance and touch sensors; nothing is required, do whichever items you like; when done, it wakes when you call its name, reacts to head pats, and zones out on its own when ignored" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★★&nbsp;+ | Learn whatever the item needs: encoder counting (PCNT), PID, wake words, PCB design | Touches all nine modules |

<sub>Parts needed → [✨ Optional sensors](../bom/README.md#optional), plus the encoders built into the motors</sub>

## ✅ Checklist

<sub>Check off whichever items I do.</sub>

**😊 More alive**

- [ ] Character art and more animations, stored in Flash (the character and the animations of her 24 expressions are already drawn, in [`assets/characters/`](../assets/characters/README.md))
- [ ] Local pet behavior: when ignored it zones out, blinks, moves a little now and then, and still reacts with no network
- [ ] Sensor reactions: being picked up (IMU), obstacle ahead (distance), head pat (touch)

**🎤 Smoother conversation**

- [ ] Offline wake word (ESP-SR WakeNet)
- [ ] Streaming recognition and streaming synthesis, replying while listening, to cut latency
- [ ] Opus codec to reduce data sent
- [ ] Short-term memory: remembers what was just talked about

<a id="hard"></a>

**🧠 Good answers to hard questions too**

- [ ] Longer answers for hard questions: keep small talk short; for hard questions it can say more, starting with "let me think"
- [ ] Fast and slow models: a fast one for small talk, a stronger one for hard questions

<img src="../docs/img/smart-answers.en.svg" alt="How hard questions get answered: small talk uses the fast model with short answers; hard questions switch to the stronger model, can say more, and start with let me think" width="100%">

**🛞 More precise driving**

- [ ] Read the encoders to measure speed, closed-loop PID, so both wheels run at the same speed and one spin is exactly 360°

**🔧 Easier to use**

- [ ] (Optional) Wi-Fi setup from a phone, so the Wi-Fi password isn't hard-coded
- [ ] Turn the power and wiring into my own PCB, replacing the breadboard

## 🪜 Step-by-step

_Whichever item I take on, I'll fill in its steps here._

<img src="../assets/stickers/done.en.svg" alt="All done!" width="130" align="right">

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="7-drive.md">← Level 7 · Hit the Road</a> &nbsp;·&nbsp; <a href="README.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="../README.md">🏠 Home</a></sub></p>
