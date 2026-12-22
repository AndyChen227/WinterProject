<p align="right"><a href="3-wheels.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › [🗺️ Roadmap](README.md) › Level 3</sub>

# Level 3 · Get Moving

<img src="../assets/home/roadmap/at-3.en.svg" alt="Roadmap: currently at Level 3, Get Moving" width="100%">

> 🎯 **When it's done**: one command and both motors turn: forward, backward, spin in place, and stop on their own when time's up. The wheels aren't bought yet, so in this level the motors just spin freely.

<img src="img/level-3.en.svg" alt="Level 3: uses the motor driver, two motors and a multimeter; teaches only PWM, switching on and off very fast, where the longer it's on the faster it turns; when done, one command turns the motors, and how the two motors work together decides the direction" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★ | [ESP32 Basics](../study/03-esp32-basics/README.md): LEDC / MCPWM (PWM)<br>[C Basics](../study/01-c-basics/README.md): multiple files (`.h` and `.c`) | 🛞 3 Motion control |

<sub>What to solder first → [🪛 What to solder](../bom/details.md#solder) ｜ Which pins the motors use → [🧵 Wiring & pins](../hardware/wiring/README.md)</sub>

<a id="motor-power"></a>

## ⚡ Decide before starting: where the motor power comes from

> The battery is in the [second batch](../bom/README.md#batch2), so I won't have it yet at this level. Pick one of three options; **not decided yet, not measured either**:

| | Option | Upside | Watch out |
| :-: | --- | --- | --- |
| A | The dev board's `5V` pin (i.e. USB power) | Nothing to buy | Motors draw a lot of current at startup and might drag the board into a reboot |
| B | 4×AA battery box (about 6 V) | A good match for 6 V motors; motor and main board power stay separate | Need to buy a battery box; its ground must be tied to the dev board's GND |
| C | Buy the second batch's 6×AA NiMH cells, charger and box early | I'll need them later anyway; motor and main board power stay separate | At 7.2 V the duty cycle must be limited; its ground must be tied to the dev board's GND |

<sub>Suggestion: try A first (free spinning only, low duty cycle), and switch to B if it reboots.</sub>

## ✅ Checklist

**① Make the motors turn**

- [ ] TB6612 + PWM to control speed and direction of both motors (wheels off the ground while tuning)

**② Put together a few moves**

- [ ] Basic moves: forward, backward, turn left, turn right, spin in place, stop
- [ ] Each move has a duration and stops automatically when time's up

**③ Leave an interface**

- [ ] Expose `move(direction, duration_ms)` and `spin(turns)` interfaces

**④ Take a measurement**

- [ ] Measure the motor startup current once with a multimeter

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 🛞 | One command turns the motors, and they stop on their own when time's up |
| ↔️ | On "forward" both motors turn the same way; on "spin in place" one goes forward and one backward |
| 🔢 | The motor startup current is written down |
| 📸 | Film a short clip and log it in that day's [journal](../journal/README.md) |

## ⚠️ Known pitfalls

| You might hit | What to do |
| --- | --- |
| The encoder cable won't go into the breadboard | One end is loose wires; solder them to pin headers first ([What to solder](../bom/details.md#solder)) |
| Can't find the motor power wires | Motor power also runs through the encoder cable: red M1, black M2 |
| Haven't bought wire strippers yet | The plan was always to buy them at this level when wiring the encoder cable, or borrow some at the MILL |
| Can't tell whether the motor is turning, or which way | Stick a small piece of tape on the shaft as a little flag |

## 🪜 Step-by-step

_When I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="2-face.md">← Level 2 · Get a Face</a> &nbsp;·&nbsp; <a href="README.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="4-voice.md">Level 4 · Hear & Speak →</a></sub></p>
