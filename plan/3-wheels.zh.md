<p align="right"><a href="3-wheels.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 3 关</sub>

# 第 3 关 · 会动

<img src="../assets/home/roadmap/at-3.svg" alt="路线图：现在在第 3 关「会动」" width="100%">

> 🎯 **做完之后**：一条命令，两个电机就转：前进、后退、原地转圈，到时间自己停。轮子还没买，这一关电机先空转。

<img src="img/level-3.svg" alt="第 3 关：用到电机驱动、两个电机、万用表；只学 PWM，很快地开开关关，开的时间越长转得越快；做完一条命令电机就转，两个电机怎么配合决定往哪走" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★ | [ESP32 入门](../study/03-esp32-basics/README.zh.md)：LEDC / MCPWM（PWM）<br>[C 入门](../study/01-c-basics/README.zh.md)：多文件（`.h` 和 `.c`） | 🛞 3 运动控制 |

<sub>哪些要先焊 → [🪛 哪些要焊](../bom/details.zh.md#solder) ｜ 电机的引脚定在哪 → [🧵 接线和引脚](../hardware/wiring/README.zh.md)</sub>

<a id="motor-power"></a>

## ⚡ 开工前先定：电机的电从哪来

> 电池在[第二批](../bom/README.zh.md#batch2)，这一关手上还没有。三条路选一条，**还没定，也没实测**：

| | 办法 | 好处 | 要小心 |
| :-: | --- | --- | --- |
| A | 开发板的 `5V` 脚（就是 USB 的电） | 不用买东西 | 电机启动那一下很吃电，可能把板子拉重启 |
| B | 4 节 AA 电池盒（约 6 V） | 和 6 V 电机正好配；电机和主控的电分开 | 要另买电池盒；它的地线要和开发板的 GND 接在一起 |
| C | 提前买第二批的 6 节镍氢 AA、充电器和电池盒 | 反正以后要买；电机和主控的电分开 | 7.2 V 要限制占空比；它的地线要和开发板的 GND 接在一起 |

<sub>建议：先试 A（只空转，占空比开小一点），会重启再换 B。</sub>

## ✅ 清单

**① 让电机转**

- [ ] TB6612 + PWM 控制两个电机的速度和方向（车轮架空调）

**② 凑出几个动作**

- [ ] 基本动作：前进、后退、左转、右转、原地转圈、停
- [ ] 每个动作带时长，到时自动停

**③ 留一个接口**

- [ ] 对外提供 `move(direction, duration_ms)`、`spin(turns)` 接口

**④ 量一量**

- [ ] 用万用表量一次电机启动电流

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🛞 | 一条命令让电机转，到时间自己停 |
| ↔️ | 「前进」时两个电机同向转，「原地转圈」时一正一反 |
| 🔢 | 记下了电机启动电流是多少 |
| 📸 | 拍一小段，记进当天的[记录](../journal/README.zh.md) |

## ⚠️ 先知道这几个坑

| 可能遇到 | 怎么办 |
| --- | --- |
| 编码器线插不进面包板 | 它一头是散线，要先焊到排针上（[哪些要焊](../bom/details.zh.md#solder)） |
| 找不到电机的电源线 | 电机电源也走编码器那根线：红 M1、黑 M2 |
| 剥线钳还没买 | 原计划就是这一关接编码器线时再买，或者去 MILL 借 |
| 看不出电机转没转、往哪转 | 在轴上贴一小段胶带当小旗子 |

## 🪜 详细步骤

_开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="2-face.zh.md">← 第 2 关 · 有脸</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="4-voice.zh.md">第 4 关 · 会听会说 →</a></sub></p>
