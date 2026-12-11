<p align="right"><a href="glossary.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › [📖 Guide](README.en.md) › 📖 Glossary</sub>

<img src="../assets/stickers/think.en.svg" alt="Hmm, let me think" width="120" align="right">

# 📖 Glossary

> Abbreviations and terms that show up in the docs, each explained roughly in one sentence.

If you hit an unfamiliar word while reading the plans and checklists, look here first. The goal is just "roughly know what it is"; once I actually study a topic, my own [course notes](../study/README.en.md) are the real reference.

[Study & repo](#learn) · [Chips & dev environment](#chip) · [Peripherals & interfaces](#periph) · [RTOS](#rtos) · [Screen](#screen) · [Audio](#audio) · [Motors & power](#motor) · [Network & AI](#net) · [Hands-on hardware](#make)

<a id="learn"></a>

## 🎓 Study & repo

| Term | What it is |
| --- | --- |
| **CS50** | Harvard's free intro computer science course. C Basics and Advanced C follow its Weeks 1–5 |
| **cs50.dev** | CS50's in-browser VS Code: open a browser and write C, no need to install a compiler |
| **problem set** | CS50's weekly assignments. Solutions can't be made public, so they're not in this repo |
| **LeetCode** | A website for practicing algorithm problems; interviews often draw questions from it |
| **README** | Each folder's "front page" file; GitHub shows it below the file list |
| **commit / push** | Two Git steps: commit saves a version locally, push uploads it to GitHub |
| **journal / pitfalls** | Journal / pitfall notes: the first is a few lines a day, the second is one write-up per problem |

<a id="chip"></a>

## 🔌 Chips & dev environment

| Term | What it is |
| --- | --- |
| **单片机 (MCU, microcontroller)** | A tiny computer with the CPU, memory, and peripherals all on one chip; embedded development means writing programs for it |
| **ESP32-S3** | A microcontroller from Espressif (乐鑫) with built-in Wi-Fi and Bluetooth; it's the car's main board chip |
| **开发板 (dev board)** | A small board with the chip, a USB port, and pins, ready to plug into a computer and develop on. This project uses Espressif's ESP32-S3-DevKitC-1-N16R8 |
| **N16R8** | Model suffix: 16 MB Flash + 8 MB PSRAM; an extra V at the end (N16R8V) means the 1.8 V version |
| **Flash** | Storage that keeps its contents without power; holds the program and images |
| **PSRAM** | Extra external working memory that's wiped when power is off; used for big chunks of data like a full screen image or audio |
| **STM32** | STMicroelectronics' microcontroller family, often asked about in interviews. Concepts like interrupts, timers, and I2C / SPI carry over to the ESP32 |
| **ESP-IDF** | Espressif's official development framework, written in C; it includes the build tools, driver libraries, and FreeRTOS |
| **`idf.py`** | ESP-IDF's command-line tool: `build` compiles, `flash` flashes, `monitor` shows serial output |
| **menuconfig** | ESP-IDF's configuration menu for turning features on or off, such as enabling PSRAM |
| **烧录 (flashing)** | Writing the compiled program into the chip's Flash |
| **串口日志 (serial log)** | Text the chip sends back to the computer over the serial port (UART), basically the chip's `printf` window |
| **裸机 (bare metal)** | No operating system; the whole program is one big loop |
| **NVS** | A storage area in ESP-IDF that keeps small data across power-offs, such as the Wi-Fi password |
| **brownout** | Undervoltage protection: when the supply voltage drops too low, the chip resets itself |
| **数据手册 (datasheet)** | The manual a manufacturer writes for each chip or module; pins, voltages, and usage are all in there |

<a id="periph"></a>

## 🧲 Peripherals & interfaces

| Term | What it is |
| --- | --- |
| **外设 (peripheral)** | A functional block on the chip other than the CPU, such as GPIO, timers, or SPI |
| **GPIO** | General-purpose input/output pin: can output high or low (light an LED) or read a level (read a button) |
| **中断 (interrupt)** | The moment something happens (like a button press), the current program is paused to handle it, then resumes |
| **轮询 (polling)** | The program keeps asking "done yet?" over and over; the opposite of interrupts |
| **DMA** | Lets hardware move large amounts of data on its own without using the CPU; great for audio and screens |
| **PWM** | Controls average power by switching on and off very fast. The fraction of time it's on is the duty cycle; changing it changes motor speed |
| **LEDC / MCPWM** | Two ESP32 peripherals that generate PWM |
| **UART** | Serial port: a two-wire (one receive, one transmit) link, most often used for printing logs |
| **I2C** | A two-wire bus (SDA, SCL) that can have several devices on it; commonly used for sensors (like a gyroscope) |
| **SPI** | A faster bus, commonly used to drive screens |
| **I2S** | An interface made specifically for digital audio; connects the microphone and amp |
| **ADC** | Analog-to-digital converter: turns a voltage into a number, e.g. to measure battery voltage |
| **PCNT** | The ESP32's pulse counter peripheral, used to count encoder pulses |
| **看门狗 (watchdog)** | A countdown timer: if the program freezes and doesn't "feed the dog" in time, the chip reboots itself |

<a id="rtos"></a>

## ⚙️ RTOS

| Term | What it is |
| --- | --- |
| **RTOS** | Real-time operating system: lets one chip do several things "at once" while making sure important things get handled on time |
| **FreeRTOS** | The most widely used open-source RTOS; ESP-IDF is built on it |
| **任务 (task)** | An independently running piece of a program in an RTOS, with its own priority and stack. The car will be split into audio, network, display, and motor tasks |
| **调度 (scheduling)** | The RTOS deciding which task runs right now. Preemptive means a higher-priority task can interrupt a lower-priority one at any time |
| **队列 (queue)** | A pipe for passing data between tasks; first in, first out |
| **信号量 (semaphore)** | A "you can start now" signal sent between tasks (or from an interrupt to a task) |
| **互斥量 (mutex)** | A lock: makes sure only one task uses a resource at a time |
| **优先级反转 (priority inversion)** | A high-priority task waits for a lock held by a low-priority task, and a medium-priority task cuts in ahead of both |
| **`FromISR`** | The FreeRTOS API suffix for functions meant for interrupt handlers (ISRs); inside an interrupt you can only call these |
| **状态机 (state machine)** | Describing a system as a few states (idle, listening, thinking, talking) and the conditions for switching between them |

<a id="screen"></a>

## 🖥️ Screen

| Term | What it is |
| --- | --- |
| **ST7789** | A driver chip common in small color screens; it receives the image to display over SPI. The 2.0" screen here uses it |
| **IPS** | A type of LCD panel whose colors don't wash out when viewed from the side |
| **LVGL** | An open-source embedded graphics library for showing images and building UIs and animations |
| **RGB565** | A color format that uses 2 bytes per pixel |
| **帧缓存 (frame buffer)** | The area in memory that holds one full screen of image |
| **局部刷新 (partial refresh)** | Redrawing only the small part that changed, not the whole screen |

<a id="audio"></a>

## 🎤 Audio

| Term | What it is |
| --- | --- |
| **MEMS 麦克风 (MEMS microphone)** | A tiny microphone built into a chip. The ICS-43434 outputs an I2S digital signal directly |
| **功放 (amplifier)** | Boosts the audio signal enough to drive a speaker. The MAX98357A is an amp with I2S input |
| **采样率 / 位深 (sample rate / bit depth)** | How many points are recorded per second (e.g. 16000 Hz) / how many bits represent each point |
| **WAV** | An uncompressed audio file format |
| **Opus** | An audio compression codec: small size, low latency |
| **环形缓冲区 (ring buffer)** | A buffer whose end wraps around to its start, so writing continues from the beginning; good for recording and sending at the same time |
| **唤醒词 (wake word)** | Call its name and it starts listening. ESP-SR is Espressif's offline speech library, and WakeNet is its wake-word model |

<a id="motor"></a>

## 🛞 Motors & power

| Term | What it is |
| --- | --- |
| **TB6612** | A dual motor driver chip: the microcontroller gives it PWM and direction signals, and it drives two motors. VM is its motor power supply pin |
| **减速电机 (gear motor)** | A motor with a gearbox: slow but strong. 50:1 is the gear ratio |
| **编码器 (encoder)** | A sensor on the motor that reports how far it has turned using pulses. CPR is counts per revolution |
| **PID / 闭环 (closed loop)** | Closed loop means measuring while adjusting: keep correcting the output based on the gap between target and measurement. PID is the most common closed-loop algorithm |
| **2S 锂电 (2S lithium battery)** | Two lithium-polymer cells in series, nominal 7.4 V |
| **降压模块 (buck converter module)** | A small board that steadily steps the battery voltage down to 5 V |
| **去耦电容 (decoupling capacitor)** | A capacitor on the power line that absorbs sudden current swings to keep the voltage steady |
| **平衡充电 (balance charging)** | Keeping every cell at the same voltage while charging; multi-cell lithium batteries need to be charged this way |
| **IMU** | Inertial measurement unit (gyroscope + accelerometer); it can sense being picked up, tilted, or knocked over |

<a id="net"></a>

## 📡 Network & AI

| Term | What it is |
| --- | --- |
| **WebSocket** | A two-way connection that stays open; the car and computer use it to send audio and commands back and forth |
| **JSON** | A text format for structured data, e.g. `{"direction": "forward"}` |
| **心跳 (heartbeat)** | "I'm still here" messages both sides send each other regularly; if they stop arriving, the link counts as dropped |
| **大模型 (large language model, LLM)** | AI models like DeepSeek and Claude that can understand and generate text |
| **语音识别 / 语音合成 (speech recognition (ASR) / text-to-speech (TTS))** | Voice to text / text to voice. edge-tts is a Python library for text-to-speech |
| **function calling** | Lets the LLM do more than talk: it can "call tools" in an agreed format, like `move(...)` |
| **system prompt** | The persona and rules written for the LLM in advance |
| **流式 (streaming)** | Sending data as it's produced instead of waiting until everything is done; used to cut latency |
| **端到端延迟 (end-to-end latency)** | The total time from when you finish speaking to when the car starts answering |

<a id="make"></a>

## 🛠️ Hands-on hardware

| Term | What it is |
| --- | --- |
| **BOM** | Bill of Materials, the parts list |
| **面包板 (breadboard)** | A board you can build circuits on by just plugging parts in, no soldering |
| **排针 (pin headers)** | A row of metal pins on a module; they have to be soldered on before it can plug into a breadboard |
| **跳线 (jumper wire)** | A wire with a pin or socket at each end, also called a Dupont wire |
| **PCB** | Printed circuit board: turning the breadboard wiring into a proper board |
| **万用表 (multimeter)** | A tool for measuring voltage, current, and continuity |
| **MILL** | UW's student makerspace, which has soldering stations you can use |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="README.en.md">← 📖 Guide</a> &nbsp;·&nbsp; <a href="../README.en.md">🏠 Home</a> &nbsp;·&nbsp; <a href="../plan/README.en.md">🗺️ Roadmap</a> &nbsp;·&nbsp; <a href="../bom/README.en.md">🛒 Parts</a></sub></p>
