<p align="right"><a href="7-drive.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 7 关</sub>

# 第 7 关 · 下地跑

<img src="../assets/home/roadmap/at-7.svg" alt="路线图：现在在第 7 关「下地跑」" width="100%">

> 🎯 **做完之后**：装上底盘和电池，拔掉 USB，在桌上自己跑；电机启动时不重启，电脑一断它就自己停。

<img src="img/level-7.svg" alt="第 7 关：用到电池、5 V 降压、轮子、底盘这些第二批元件；只学供电，电池一路直接给电机，一路降压给主控；做完拔掉 USB 在桌上自己跑，不重启，断网自己停" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★★ | 没有对应的课<br>看懂 [🔋 供电图](../hardware/README.zh.md#power)，会用万用表量电压和电流 | 🔋 8 电源与车身<br>🧩 7 系统集成 |

<sub>要用的元件 → [🚗 第二批](../bom/README.zh.md#batch2)（第 5 关快做完时下单） ｜ 哪些要焊 → [🪛 哪些要焊](../bom/details.zh.md#solder)</sub>

## ✅ 清单

**① 下地之前，先装好保险**

- [ ] 心跳：收不到就让运动模块停车
- [ ] 安全保护：动作限时、断网停车、看门狗

**② 换成电池供电**

- [ ] 电源方案：6 节镍氢 AA（7.2 V）直供电机，Pololu 降压 5 V 给 ESP32 和功放，用电池盒自带的开关当总开关，加去耦电容
- [ ] 电机慢慢加速（软启动），并限制最高速度，别冲下桌子
- [ ] 测电机启动时的峰值电流和电压跌落，确认不会触发 brownout
- [ ] 电池电压检测（ADC 分压），低电量时换表情提醒

**③ 装上车身**

- [ ] 底盘：固定电机、电池、主控、屏幕，麦克风和喇叭隔开 5 cm 以上
- [ ] 电池压在底盘最低处，屏幕（2.0 寸，13.5 g）装在车头，实测重心和会不会翻
- [ ] 测续航

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🗣️ | 在桌上说「转个圈」，整台车真的原地转起来 |
| 📴 | 把电脑上的服务关掉，小车自己停下来 |
| 🔋 | 拔掉 USB，只靠电池在桌上跑，电机启动时不重启 |
| 🏆 | [首页成绩单](../README.zh.md#results)填上了续航 |
| 📸 | 录一段它在桌上跑的视频，记进当天的[记录](../journal/README.zh.md) |

> [!WARNING]
> **电池**：用镍氢充电 AA，不用碱性的（[为什么](../bom/details.zh.md#battery)）。6 节一起充、一起换，正负极别装反、别短路。

## 🪜 详细步骤

_开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="6-command.zh.md">← 第 6 关 · 听指挥</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="8-pet.zh.md">第 8 关 · 像宠物 →</a></sub></p>
