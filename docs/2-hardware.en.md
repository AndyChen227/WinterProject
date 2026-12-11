<p align="right"><a href="2-hardware.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [📖 Guide](README.en.md) › ② What's inside</sub>

# ② What's inside

<img src="img/hardware.en.svg" alt="What's inside: the ESP32-S3 main board connects to the microphone, amp and speaker, screen, and motors, talks to the computer over Wi-Fi, and runs on a battery" width="100%">

| | Part | Model | Connects to main board via | What it does on the car |
| :-: | --- | --- | :-: | --- |
| 🧠 | Main board | ESP32-S3-DevKitC-1-N16R8 | | Runs the whole body: listening, talking, display, wheels |
| 🎤 | Microphone | ICS-43434 | I2S | Hears you talk |
| 🔊 | Amp + speaker | MAX98357A + 3 W 4 Ω speaker | I2S | Speaks the reply |
| 🖥️ | Screen | 2.0" 320×240 IPS (ST7789) | SPI | Shows faces and animations |
| 🛞 | Motor driver + motors ×2 | TB6612FNG + 50:1 gear motors (with encoders) | PWM<br><sub>Encoders use PCNT</sub> | Forward, backward, spinning |
| 🔋 | Battery + buck converter | 2S lithium battery 7.4 V + Pololu D24V50F5 | | Lets it go cordless |
| ✨ | Optional sensors | LSM6DSOX · VL53L0X · touch module | I2C | Being picked up, obstacles, head pats |

<sub>Prices and purchase links are in the [🛒 parts list](../bom/README.en.md); exactly which pin each wire goes to is in [🧵 Wiring](../hardware/wiring/README.en.md).</sub>

## 🤔 Why these choices

| Choice | Reason |
| --- | --- |
| ESP32-S3, not STM32 | It needs Wi-Fi to talk to the LLM; this chip has Wi-Fi built in and enough memory for audio and the screen |
| Small 2.0" screen | Lighter and doesn't make the car top-heavy; the Xiaozhi firmware has a ready-made option for it, so it's beginner-friendly |
| Battery feeds two separate power rails | Motors starting up won't drag the voltage down and reboot the main board ([power diagram](../hardware/README.en.md#power)) |
| Get everything working on a breadboard first, then build the car | That's the order every successful open-source build follows |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="1-conversation.en.md">← ① One conversation</a> &nbsp;·&nbsp; <a href="README.en.md">📖 Guide</a> &nbsp;·&nbsp; <a href="3-software.en.md">③ How the software is split up →</a></sub></p>
