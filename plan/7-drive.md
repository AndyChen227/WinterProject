<p align="right"><a href="7-drive.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › [🗺️ Roadmap](README.md) › Level 7</sub>

# Level 7 · Hit the Road

<img src="../assets/home/roadmap/at-7.en.svg" alt="Roadmap: currently at Level 7, Hit the Road" width="100%">

> 🎯 **When it's done**: with the chassis and battery on, unplug USB and it drives around the desk by itself; it doesn't reboot when the motors start, and it stops on its own if the computer goes away.

<img src="img/level-7.en.svg" alt="Level 7: uses second-batch parts like the battery, 5 V buck converter, wheels and chassis; teaches only power, with the battery feeding the motors directly on one path and stepped down for the main board on the other; when done, unplug USB and it drives around the desk by itself, doesn't reboot, and stops if the network drops" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★★ | No matching course<br>Understand the [🔋 power diagram](../hardware/README.md#power), and know how to measure voltage and current with a multimeter | 🔋 8 Power & body<br>🧩 7 System integration |

<sub>Parts needed → [🚗 Second batch](../bom/README.md#batch2) (ordered when Level 5 is nearly done) ｜ What to solder → [🪛 What to solder](../bom/details.md#solder)</sub>

## ✅ Checklist

**① Before it hits the floor, set up the safety nets**

- [ ] Heartbeat: if it stops arriving, the motion module stops the car
- [ ] Safety: time limits on moves, stop when the network drops, watchdog

**② Switch to battery power**

- [ ] Power plan: 6×AA NiMH (7.2 V) feeds the motors directly, a Pololu 5 V buck converter powers the ESP32 and amp, the battery box's built-in switch is the main switch, plus decoupling capacitors
- [ ] Ramp the motors up slowly (soft start) and cap the top speed so it doesn't drive off the desk
- [ ] Measure peak current and voltage drop at motor startup, and confirm it won't trigger a brownout
- [ ] Battery voltage sensing (ADC voltage divider), with an expression change as a low-battery warning

**③ Put it in a body**

- [ ] Chassis: mount the motors, battery, main board and screen; keep the mic and speaker at least 5 cm apart
- [ ] Battery at the lowest point of the chassis, screen (2.0", 13.5 g) at the front; measure the center of gravity and whether it tips over
- [ ] Measure battery life

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 🗣️ | Say "spin around" on the desk and the whole car really spins in place |
| 📴 | Shut down the service on the computer and the car stops by itself |
| 🔋 | Unplug USB and it drives around the desk on battery alone, without rebooting when the motors start |
| 🏆 | Battery life is filled in on the [Home Scorecard](../README.md#results) |
| 📸 | Record a video of it driving on the desk and log it in that day's [journal](../journal/README.md) |

> [!WARNING]
> **Batteries**: use rechargeable NiMH AA, not alkaline ([why](../bom/details.md#battery)). Charge and swap all 6 together, and never reverse or short them.

## 🪜 Step-by-step

_When I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="6-command.md">← Level 6 · Follow Orders</a> &nbsp;·&nbsp; <a href="README.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="8-pet.md">Level 8 · Be a Pet →</a></sub></p>
