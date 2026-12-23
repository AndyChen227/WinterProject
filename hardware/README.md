<!-- hardware/ — Wiring diagrams, pin map, and power design -->

<p align="right"><a href="README.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › 🔌 Hardware</sub>

<img src="img/cover.en.svg" alt="Hardware hardware/: how it's wired, how it's powered" width="100%">

| | What's here | Where | Starts at |
| :-: | --- | --- | :-: |
| 🧵 | Wiring diagrams, pin assignment table | [`wiring/`](wiring/README.md) | Parts Check |
| 🚙 | Chassis and body drawings, photos | `chassis/` | Level 7 <sub>created then</sub> |
| 🟩 | My own power / main PCB | `pcb/` | Level 8 <sub>created then</sub> |

<sub>Which parts to buy → [🛒 Parts](../bom/README.md) ｜ What each part does → [② What's inside](../docs/2-hardware.md)</sub>

<a id="power"></a>

## 🔋 Power

<img src="img/power.en.svg" alt="Power: the battery feeds the motor driver directly; a second branch steps down to 5 V for the main board and amp" width="100%">

| | Why |
| --- | --- |
| **Two separate branches** | Motors draw a big surge the moment they start. Keeping them separate stops that from dragging the voltage down and resetting the main board |
| **The motors are 6 V** | The battery is 7.2 V (6×AA NiMH), so the PWM duty cycle is limited in software to protect the motors |
| **While still on the desk** | The main board runs on USB power. The battery doesn't come until Level 7; where the motors get power before then is decided in [Level 3](../plan/3-wheels.md#motor-power) |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="wiring/README.md">🧵 Wiring and pins →</a></sub></p>
