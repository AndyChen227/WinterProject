<p align="right"><a href="README.md"><img src="../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.en.md) › [📚 Study](../README.en.md) › 04 · FreeRTOS</sub>

# ⚙️ 04 · FreeRTOS

> Let the car do several things at once: tasks, queues, semaphores, scheduling.

| 🗓️ When | 🧰 Platform | 🎯 Done when |
| --- | --- | --- |
| 2027.01 | Learn it directly on the ESP32<br><sub>ESP-IDF runs on FreeRTOS underneath</sub> | The car's code is split into audio, network, display, and motor tasks that pass commands through queues |

## 📒 Notes

| # | Topic | Note | Code | Date | Mastery |
| :-: | --- | :-: | :-: | :-: | :-: |
| | <sub>No notes yet; add a row here after finishing the first topic</sub> | | | | |

<sub>✍️ Start a new note by copying the [note template](../NOTE_TEMPLATE.md), then add a row to this table. Full flow on the [Study page](../README.en.md#flow).</sub>

## 🧠 Topics

- [ ] Why an RTOS: the limits of a bare-metal super loop
- [ ] FreeRTOS in ESP-IDF: `xTaskCreatePinnedToCore`, splitting tasks across two cores
- [ ] Tasks: creation, priority, stack size, task states
- [ ] Scheduling: preemption, time slicing, `vTaskDelay` vs `vTaskDelayUntil`
- [ ] Queues: passing data between tasks
- [ ] Semaphores: binary and counting; how an interrupt notifies a task
- [ ] Mutexes and priority inversion
- [ ] Software timers
- [ ] Which APIs can be called from an interrupt (the `FromISR` versions)
- [ ] Stack overflow detection, checking task usage

## 💪 Practice ideas

Start with three tasks: LED blink, serial print, button detection, and use a queue to send button events to the print task. Once that works, split the pet car's code into tasks.

---

<p align="center"><sub><a href="../03-esp32-basics/README.en.md">← 🔌 03 · ESP32 Basics</a> &nbsp;·&nbsp; <a href="../README.en.md">📚 Study</a> &nbsp;·&nbsp; <a href="../05-interview-prep/README.en.md">💼 05 · Interview Prep →</a></sub></p>
