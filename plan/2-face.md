<p align="right"><a href="2-face.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › [🗺️ Roadmap](README.md) › Level 2</sub>

# Level 2 · Get a Face

<img src="../assets/home/roadmap/at-2.en.svg" alt="Roadmap: currently at Level 2, Get a Face" width="100%">

> 🎯 **When it's done**: a face on the screen that changes expressions and blinks. When another module calls `set_emotion("happy")`, it switches.

<img src="img/level-2.en.svg" alt="Level 2: uses the screen and the main board; teaches only SPI, sending the image to the screen bit by bit in time with a clock; when done, the screen shows a face that changes expressions and blinks" width="100%">

| ⭐ Difficulty | 📚 Learn first | 🧩 Module |
| :-: | --- | --- |
| ★★ | [Advanced C](../study/02-c-advanced/README.md): structs, pointers<br>[ESP32 Basics](../study/03-esp32-basics/README.md): SPI, LVGL, Flash vs. PSRAM | 😊 2 Facial expressions |

<sub>No need to touch the screen wiring; it stays [as wired for the Parts Check](../hardware/wiring/README.md).</sub>

<p align="center">
<a href="../assets/characters/README.md"><img src="../assets/characters/misaka/anim/05-happy.gif" alt="Happy" width="96"><img src="../assets/characters/misaka/anim/06-sad.gif" alt="Sad" width="96"><img src="../assets/characters/misaka/anim/03-think.gif" alt="Thinking" width="96"><img src="../assets/characters/misaka/anim/07-sleepy.gif" alt="Sleepy" width="96"></a>
</p>

<p align="center"><sub>Happy · Sad · Thinking · Sleepy ｜ The character is already drawn: stills and animations of all 24 expressions are in <a href="../assets/characters/README.md">🎭 On-screen character</a></sub></p>

## ✅ Checklist

**① Get the screen to light up**

- [ ] Drive the ST7789 screen (320×240) over SPI and draw an image

**② Draw a few faces**

- [ ] Hook up LVGL and show 3–4 static expressions (happy, sad, thinking, sleepy)

**③ Bring the face to life**

- [ ] Expression animation: blinking, mouth moving while talking. Draw the full body image only once, then redraw only the small eye and mouth areas (partial refresh)

**④ Leave an interface**

- [ ] Expose a `set_emotion(name)` interface for the AI and the state machine to call

## 🧪 How to pass

| | What you see |
| :-: | --- |
| 🖥️ | The face on screen is drawn by my own program, not the Xiaozhi firmware |
| 😊 | One command, one expression change |
| 👀 | Left alone, it blinks on its own |
| 📸 | Film a short clip and log it in that day's [journal](../journal/README.md) |

<details>
<summary>🧷 <b>Settings Xiaozhi uses for this screen (a good starting point)</b></summary>

| | Xiaozhi's value |
| --- | --- |
| Resolution | 240 wide × 320 high (portrait) |
| Invert colors | On |
| Color order | RGB |
| Mirror, swap XY | Both off |
| SPI | Mode 0, 40 MHz |

<sub>Source: the <code>ST7789 240*320, IPS</code> section of the Xiaozhi firmware's <a href="https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h"><code>config.h</code></a>, and <code>compact_wifi_board_lcd.cc</code> in the same folder (version read on 2026-12-06).</sub>

</details>

<details>
<summary>📐 <b>Quick math: how much memory the screen needs, how fast it can refresh</b></summary>

| | |
| --- | --- |
| One full screen | 320×240 × 2 bytes (RGB565) ≈ 150 KB |
| Where it goes | It fits in the chip's internal 512 KB RAM but would be tight, so the frame buffer goes in PSRAM (the main board has at least 8 MB, plenty) |
| How fast | At 40 MHz SPI, a full-screen refresh tops out around 30 fps; refreshing only the small eye and mouth areas easily gets several tens of fps |
| Where images live | Character images are compressed and stored in Flash; if there are too many, use the microSD slot on the screen board |
| How many wires | 6 for the screen (SCK, MOSI, CS, DC, RST, backlight). The screen has no touch; "head pats" use the optional capacitive touch module |

</details>

## ⚠️ Known pitfalls

| You might hit | What to do |
| --- | --- |
| Screen stays dark, or shows garbage | First flash the Xiaozhi firmware back to see if the screen is still OK (it was fine at the Parts Check), then check my own pins and init code |
| Colors look like a photo negative, or red and blue are swapped | It's the "invert colors" and "color order" settings; compare with Xiaozhi's values above |
| Want landscape, but the image is portrait | This screen is natively portrait. For landscape, turn on "swap XY", then mirror as needed |

## 🪜 Step-by-step

_When I start this level, I'll fill this in one step at a time._

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="1.5-checkout.md">← Checkpoint · Parts Check</a> &nbsp;·&nbsp; <a href="README.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="3-wheels.md">Level 3 · Get Moving →</a></sub></p>
