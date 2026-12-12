<p align="right"><a href="1-light.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🗺️ 计划](README.zh.md) › 第 1 关</sub>

# 第 1 关 · 会亮

<img src="../assets/home/roadmap/at-1.svg" alt="路线图：现在在第 1 关「会亮」" width="100%">

> 🎯 **做完之后**：按一下板子上的按键，灯换一种颜色；电脑上能看到它打印的字，还能敲命令指挥它。全是自己写的 C 程序。

<img src="img/level-1.svg" alt="第 1 关：用到主控板和 USB 数据线；只学 GPIO，一根引脚等于一个开关；做完按一下按键灯换颜色，电脑上能看到它打印的字" width="100%">

| ⭐ 难度 | 📚 先学会 | 🧩 模块 |
| :-: | --- | --- |
| ★ | [C 入门](../study/01-c-basics/README.zh.md)：变量、`if`、循环、函数<br>[ESP32 入门](../study/03-esp32-basics/README.zh.md)：开发环境、GPIO、按键中断、串口 | 🧰 1 开发环境与硬件验收 |

<sub>板子和线到了没 → [🧾 下单记录](../bom/orders.zh.md) ｜ 程序放哪 → [💾 firmware/](../firmware/README.zh.md)</sub>

## ✅ 清单

**① 装好工具**

- [ ] 装好 ESP-IDF v6.x，能编译、烧录、看串口日志

**② 让它打字、让灯亮**

- [ ] 自己写串口打印
- [ ] 自己写点灯（板载 RGB 灯：v1.1 版在 GPIO38，老版 v1.0 在 GPIO48，看板子上印的版本）

**③ 让它听按键**

- [ ] 自己写按键中断：按一下，灯换一种颜色

**④ 留一个「遥控器」**

- [ ] 串口命令行：后面每个模块都能用命令手动触发

## 🧪 怎么算过关

| | 看到什么 |
| :-: | --- |
| 💡 | 灯按自己写的节奏亮灭 |
| 🔘 | 按一下按键，灯立刻换一种颜色（用的是中断，不是一直问） |
| ⌨️ | 在串口里敲一条命令，板子照着做 |
| 📸 | 拍一小段，记进当天的[记录](../journal/README.zh.md) |

<a id="pitfalls"></a>

## ⚠️ 先知道这几个坑

| 可能遇到 | 怎么办 |
| --- | --- |
| 电脑认不出开发板 | 多半是 USB 线只能充电，换一根写明能传数据的。板上有两个 Micro-USB 口，先用官方指南里叫 USB-to-UART 的那个 |
| 把灯的引脚拉高，灯不亮 | 板载灯是「可寻址」RGB 灯，要按它的格式发颜色数据。用 ESP-IDF 的 `led_strip` 组件，官方 `blink` 例程就是这么点的 |
| 引脚号写对了还是不亮 | 再看一眼板子版本：v1.0 是 GPIO48，v1.1 是 GPIO38 |
| 按着按键上电，程序不跑 | 这个按键是 BOOT 键，接在 GPIO0（启动配置脚）。上电和复位的瞬间别按它，程序跑起来以后才当普通按键用 |
| 按一下，颜色跳了好几次 | 按键会抖。两次触发隔得太近（几十毫秒内）的，忽略掉 |
| 在中断函数里打印，程序崩了 | 中断里只记一下「按过了」，打印和换颜色放到外面做 |

<details>
<summary>📎 <b>这一页的引脚是从哪来的</b></summary>

| 内容 | 来源 |
| --- | --- |
| RGB 灯的引脚和类型、两个 USB 口、BOOT 键的作用 | 乐鑫的 [ESP32-S3-DevKitC-1 用户指南](https://docs.espressif.com/projects/esp-dev-kits/zh_CN/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html)（2026-12-06 查的） |
| BOOT 键在 GPIO0 | 小智固件 [`config.h`](https://github.com/78/xiaozhi-esp32/blob/64fce182127080bcb7854c13206dc37a60ccd217/main/boards/bread-compact-wifi-lcd/config.h) 里的 `BOOT_BUTTON_GPIO` |

这几条都是查资料得到的，还没在自己的板子上试过。

</details>

## 🪜 详细步骤

_板子到了、开始做这一关时，在这里一步一步补。_

<img src="../assets/deco/divider-tracks.svg" alt="" width="100%">

<p align="center"><sub><a href="README.zh.md">← 🗺️ 计划</a> &nbsp;·&nbsp; <a href="1.5-checkout.zh.md">检查站 · 验货 →</a></sub></p>
