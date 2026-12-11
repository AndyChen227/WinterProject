<p align="right"><a href="README.md"><img src="../../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [📚 学习](../README.zh.md) › 04 · FreeRTOS</sub>

# ⚙️ 04 · FreeRTOS

> 让小车同时做好几件事：任务、队列、信号量、调度。

| 🗓️ 时间 | 🧰 平台 | 🎯 完成标准 |
| --- | --- | --- |
| 2027.01 | 直接在 ESP32 上学<br><sub>ESP-IDF 底层就是 FreeRTOS</sub> | 小车代码拆成音频、网络、显示、电机几个任务，用队列传指令 |

## 📒 笔记

| # | 知识点 | 笔记 | 代码 | 日期 | 掌握 |
| :-: | --- | :-: | :-: | :-: | :-: |
| | <sub>还没有笔记，学完第一个知识点后在这里加一行</sub> | | | | |

<sub>✍️ 新笔记从 [笔记模板](../NOTE_TEMPLATE.md) 复制，写完在这张表里加一行。完整流程见 [学习首页](../README.zh.md#flow)。</sub>

## 🧠 知识点

- [ ] 为什么需要 RTOS：裸机大循环的局限
- [ ] ESP-IDF 里的 FreeRTOS：`xTaskCreatePinnedToCore`，双核怎么分任务
- [ ] 任务：创建、优先级、栈大小、任务状态
- [ ] 调度：抢占式、时间片、`vTaskDelay` vs `vTaskDelayUntil`
- [ ] 队列：任务间传数据
- [ ] 信号量：二值信号量、计数信号量，中断里怎么通知任务
- [ ] 互斥量与优先级反转
- [ ] 软件定时器
- [ ] 中断里能调用哪些 API（`FromISR` 版本）
- [ ] 栈溢出检测、看任务占用

## 💪 练习建议

先做三个任务：LED 闪烁、串口打印、按键检测，用队列把按键事件传给打印任务。跑通后再把宠物小车的代码拆成任务。

---

<p align="center"><sub><a href="../03-esp32-basics/README.zh.md">← 🔌 03 · ESP32 入门</a> &nbsp;·&nbsp; <a href="../README.zh.md">📚 学习</a> &nbsp;·&nbsp; <a href="../05-interview-prep/README.zh.md">💼 05 · 面试准备 →</a></sub></p>
