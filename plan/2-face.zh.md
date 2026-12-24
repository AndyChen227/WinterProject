<p align="right"><a href="2-face.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 2 关</sub>

# 第 2 关 · 有脸

<img src="../assets/home/roadmap/at-2.svg" alt="路线图：现在在第 2 关「有脸」" width="100%">

> 🎯 **做完之后**：屏幕上有一张脸，会换表情、会眨眼。别的模块喊一声 `set_emotion("happy")`，它就换。

<img src="img/level-2.svg" alt="第 2 关：用到屏幕和主控板；只学 SPI，跟着节拍一位一位把画面送给屏幕；做完屏幕上有一张脸，会换表情、会眨眼" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★★ | [C 进阶](../study/02-c-advanced/README.zh.md)：结构体、指针<br>[ESP32 入门](../study/03-esp32-basics/README.zh.md)：SPI、LVGL、Flash 和 PSRAM 的区别 | 😊 2 表情显示 |

<sub>屏幕的线不用动，还是[验货时的接法](../hardware/wiring/README.zh.md)。</sub>

<p align="center">
<a href="../assets/characters/README.zh.md"><img src="../assets/characters/misaka/anim/05-happy.gif" alt="开心" width="96"><img src="../assets/characters/misaka/anim/06-sad.gif" alt="难过" width="96"><img src="../assets/characters/misaka/anim/03-think.gif" alt="思考" width="96"><img src="../assets/characters/misaka/anim/07-sleepy.gif" alt="困" width="96"></a>
</p>

<p align="center"><sub>开心 · 难过 · 思考 · 困 ｜ 要显示的角色已经画好，24 个表情的静态图和动图都在 <a href="../assets/characters/README.zh.md">🎭 屏幕上的角色</a></sub></p>

## ✅ 清单

**① 让屏幕亮**

- [ ] SPI 驱动 ST7789 屏（320×240），刷一张图

**② 画出几张脸**

- [ ] 接入 LVGL，显示 3–4 个静态表情（开心、难过、思考、困）

**③ 让脸动起来**

- [ ] 表情动画：眨眼、说话时嘴巴动。身体整张图只画一次，之后只重画眼睛和嘴巴那一小块（局部刷新）

**④ 留一个接口**

- [ ] 对外提供 `set_emotion(name)` 接口，供 AI 和状态机调用

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 🖥️ | 屏幕上的脸是自己的程序画的，不是小智固件的 |
| 😊 | 一条命令换一个表情 |
| 👀 | 放着不管，它自己会眨眼 |
| 📸 | 拍一小段，记进当天的[记录](../journal/README.zh.md) |

<details>
<summary>🧷 <b>小智在这块屏上用的设置（可以当起点）</b></summary>

| | 小智的值 |
| --- | --- |
| 分辨率 | 宽 240 × 高 320（竖着的） |
| 反色 | 开 |
| 颜色顺序 | RGB |
| 镜像、交换 XY | 都关 |
| SPI | 模式 0，40 MHz |

<sub>来源：小智固件 <a href="https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h"><code>config.h</code></a> 里 <code>ST7789 240*320, IPS</code> 那一段，和同一文件夹的 <code>compact_wifi_board_lcd.cc</code>（2026-12-06 读的版本）。</sub>

</details>

<details>
<summary>📐 <b>算一算：屏幕要多少内存、能刷多快</b></summary>

| | |
| --- | --- |
| 一整屏 | 320×240 × 2 字节（RGB565）≈ 150 KB |
| 放哪 | 芯片内部 512 KB 内存放得下但会很挤，所以帧缓存放 PSRAM（主控板有 8 MB 以上，够用） |
| 多快 | SPI 40 MHz 时整屏刷新最多约 30 帧/秒；只刷眼睛、嘴巴的小区域能轻松几十帧 |
| 图存哪 | 角色图压缩后存 Flash；图太多就用屏幕板上的 microSD 卡槽 |
| 几根线 | 屏幕 6 根（SCK、MOSI、CS、DC、RST、背光）。屏幕不带触摸，「摸摸头」用可选的电容触摸模块 |

</details>

## ⚠️ 先知道这几个坑

| 可能遇到 | 怎么办 |
| --- | --- |
| 屏幕不亮，或者花屏 | 先烧回小智固件，看屏幕还好不好（验货时是好的），再查自己的引脚和初始化 |
| 颜色像底片，或者红蓝反了 | 是「反色」和「颜色顺序」两个设置，对照上面小智用的值 |
| 想横着显示，画面却是竖的 | 这块屏本身是竖的。横着用要打开「交换 XY」，再按需要镜像 |

## 🪜 详细步骤

_开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="1.5-checkout.zh.md">← 检查站 · 验货</a> &nbsp;·&nbsp; <a href="README.zh.md">🗺️ 计划</a> &nbsp;·&nbsp; <a href="3-wheels.zh.md">第 3 关 · 会动 →</a></sub></p>
