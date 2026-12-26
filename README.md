<!-- AI-Pet-Car — Home page: meet the AI pet car -->

<p align="right"><a href="README.zh.md"><img src="assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<div align="center">

<img src="assets/home/banner.en.svg" alt="AI Pet Car: a desktop buddy that chats, makes faces, and runs around" width="100%">

**You talk to it, it answers out loud, and the face on its screen changes with the mood. Say "spin around," and it actually spins.**<br>
<sub>ESP32-S3 · C + FreeRTOS · large language model (LLM) chat ｜ Built from scratch, with the whole journey recorded in this repo</sub>

[📖 Guide](docs/README.md) &nbsp;·&nbsp; [🗺️ Roadmap](plan/README.md) &nbsp;·&nbsp; [🛒 Parts](bom/README.md) &nbsp;·&nbsp; [🔌 Hardware](hardware/README.md) &nbsp;·&nbsp; [📅 Journal](journal/README.md) &nbsp;·&nbsp; [📚 Study](study/README.md)

</div>

## 👀 Meet the car

<img src="assets/home/anatomy.en.svg" alt="Meet the car: the microphone is its ears, the screen is its face, the speaker is its mouth, the motors are its legs, the battery is its belly, and the ESP32-S3 is its brain; the real thinking happens in an LLM on the computer" width="100%">

## 💬 How it understands you

<img src="docs/img/how-it-talks.en.svg" alt="One conversation: you speak, the car records and sends it to the computer, the computer recognizes, thinks, and synthesizes speech, then the car talks, changes its face, and moves" width="100%">

<sub>Want to see how the hardware connects and how the software is split up? → [📖 Guide](docs/README.md). The overall design is inspired by the open-source project Xiaozhi AI (xiaozhi-esp32); all the code is my own.</sub>

<a id="face"></a>

## 🎭 Who lives on the screen

<div align="center">

| <img src="assets/characters/misaka/anim/01-idle.gif" alt="Idle" width="110"> | <img src="assets/characters/misaka/anim/02-listen.gif" alt="Listening" width="110"> | <img src="assets/characters/misaka/anim/03-think.gif" alt="Thinking" width="110"> | <img src="assets/characters/misaka/anim/04-talk.gif" alt="Talking" width="110"> | <img src="assets/characters/misaka/anim/05-happy.gif" alt="Happy" width="110"> | <img src="assets/characters/misaka/anim/24-railgun.gif" alt="Railgun" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| Idle | Listening | Thinking | Talking | Happy | Railgun |

<sub>She listens while you talk, thinks it over, then answers, and her mood shows on her face. All 24 expressions are in [🎭 On-screen character](assets/characters/README.md); getting her onto the car is [Level 2](plan/2-face.md) work.</sub>

</div>

<a id="now"></a>

## 🚦 Where it's at

<!-- Each time the car moves forward one step, change only the file name on the line below: at-start → at-1 → at-checkout → at-2 → at-3 → at-4 → at-5 → at-6 → at-7 → at-8 → finished -->
<img src="assets/home/roadmap/at-start.en.svg" alt="The car's roadmap: eight levels plus one checkpoint; it hasn't set off yet and is waiting for the main board to arrive" width="100%">

<div align="center">

| 📍 The car | 🛒 Parts | 📚 Learning by doing |
| :-: | :-: | :-: |
| Getting ready; [Level 1](plan/1-light.md) starts as soon as the main board and USB cable arrive | Motors, driver and jumper wires are here; [main board and screen on the way](bom/orders.md), mic and amp being re-sent | [C Basics](study/01-c-basics/README.md), course 1 of 5 |

<sub>Updated every Sunday · How the eight levels are split: [🗺️ Roadmap](plan/README.md) · What I did each day: [📅 streak wall](journal/README.md#wall)</sub>

</div>

## 🧭 Repo map

<img src="assets/home/repo-map.en.svg" alt="Repo map: docs is the Guide, plan is the Roadmap, bom is Parts, hardware is Hardware, firmware is Firmware, server is the AI Service, journal is the Journal, study is Study, assets is Artwork" width="100%">

<a id="results"></a>

## 🏆 Scorecard

<div align="center">

| ⏱️ From speaking to first reply | 🎮 Supported moves | 🔋 Battery life | 🎬 Demo video |
| :-: | :-: | :-: | :-: |
| TBD | TBD | TBD | TBD |

<sub>Filled in once the matching level is done; what to measure is listed in [plan](plan/README.md#show).</sub>

</div>

<img src="assets/deco/footer.en.svg" alt="Back at it tomorrow" width="100%">

<div align="center">
<sub>All illustrations were drawn in code for this project; the scripts are in <a href="assets/src/README.md">assets/src</a>. The character on the screen is a non-commercial fan render: <a href="assets/characters/misaka/README.md#credits">source and rights</a>.</sub>
</div>
