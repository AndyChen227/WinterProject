<p align="right"><a href="details.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🛒 采购清单](README.zh.md) › 📝 细节</sub>

# 📝 细节：要查的时候再看

> 清单那一页只说「买什么、多少钱、干嘛用」。型号的细枝末节、踩过的缺货坑、到货后要做的事，都收在这里。

[下单前注意](#notice) · [为什么屏幕换成 2.0 寸](#screen) · [型号小字](#fine) · [到货后哪些要焊](#solder)

<a id="notice"></a>

## ⚠️ 下单前注意

| | 注意什么 | 怎么办 |
| :-: | --- | --- |
| 🎤 | 麦克风 ICS-43434 **已被 Adafruit 标为停产**，目前还有库存 | 买不到就换 Adafruit SPH0645（#3421），接线和用法基本一样 |
| 🧠 | 主控认准 `ESP32-S3-DevKitC-1-N16R8` | 别买第三方杂牌板。2026-12-17 因 Mouser 缺货改买 WROOM-2 版 Adafruit #5364：它的 GPIO47、48 是 1.8 V（[乐鑫 WROOM-2 数据手册](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-2_datasheet_en.pdf)），接线表里屏幕 MOSI 用的 GPIO47 要换，到货前改好接线表 |
| 🔌 | 这块主控是 **Micro-USB** 口 | 要一根能传数据的 Micro-USB 线 |
| 🔋 | 电池这款默认是 Deans（T 型）接头 | 买对应的公头，或者换成 XT30 版本，和「电容、开关、接头」那一项保持一致 |
| 🧯 | 锂电池安全 | 只用平衡充电器充，充的时候放防爆袋里、有人看着；鼓包的电池不要再用 |

<details>
<summary>🧠 <b>主控为什么是 N16R8，还有哪些备选</b></summary>

- 原定的 N8R8 已停产，外接天线的 1U-N8R8 在 DigiKey 缺货到 2027-02。
- N16R8 是乐鑫官方新款：3.3 V、板载天线、16 MB Flash + 8 MB PSRAM。2026-12-04 Mouser 现货 0，在途 91 块预计 12-10，所以是预订。
- 备选一：Waveshare `ESP32-S3-DEV-KIT-N16R8-M`（$10.99，和 DevKitC-1 引脚兼容、USB-C，但只能从深圳发，运费贵）。
- 备选二：Adafruit Metro ESP32-S3 #5500（$24.95，有现货，但不能直接插面包板，小智要自己改引脚配置）。
- 备选三（2026-12-16 已下单）：Adafruit `ESP32-S3-DevKitC-1` WROOM-2 #5364（乐鑫官方板，32 MB Flash，$19.95 有现货，Micro-USB）。PSRAM 页面标题写 16 MB、正文写 8 MB，没核实。

</details>

<a id="screen"></a>

## 🖥️ 为什么屏幕换成 2.0 寸

<sub>2026-12-04 改的。原定 Waveshare 3.5" 触摸屏（ST7796S）。</sub>

| 原因 | 说明 |
| --- | --- |
| 更轻 | 小车重心放在移动上，屏幕只要放一个角色的大头照和表情；小屏不把车身顶高 |
| 省运费 | 原来那块只能从深圳发，运费 $35 以上；Adafruit 美国本土发货，当时有现货 |
| 好上手 | 小智固件有现成选项 `ST7789 240*320`（还是默认值），ESP-IDF 和 LVGL 也都有 ST7789 驱动 |
| 好看 | IPS 屏，侧面看颜色不发白 |
| 代价 | 不带触摸。想要「摸摸头」就用可选清单里的电容触摸模块，贴在车壳上 |

<sub>对比过的同类小屏（都是 Adafruit、小智都有现成选项）：1.54" 240×240 #3787、1.69" 280×240 圆角 #5206、1.28" 圆屏 GC9A01 #6178。</sub>

<a id="fine"></a>

## 🔎 型号小字

| 元件 | 小字 |
| --- | --- |
| 主控板 | 模组 WROOM-1-N16R8；Mouser 货号 356-ESP32S3DKC1N16R8 |
| 屏幕 | Adafruit #4311，驱动 ST7789，SPI；59.2 × 35.5 × 3.7 mm，13.5 g；Mouser 货号 485-4311 |
| 电机 | Pololu #5160：50:1 Micro Metal Gearmotor HP 6V，12 CPR 编码器（后接口） |
| 编码器线 | Pololu #4763，一头是插头，另一头是散线 |
| 电机支架 | Pololu #989，黑色一对，带 4 套 #2-56 螺丝螺母；32 mm 轮子不是内凹轮毂，用普通款即可 |
| 电池 | Gens ace 2S 7.4 V 1000 mAh 45C 锂聚合物电池 |
| 跳线 | Adafruit #758；官网缺货，同款走 DigiKey 1528-1154-ND |
| 剥线钳 | 原定的 Klein 11057 在 DigiKey 已涨到 $31.45，所以换成 Jonard |

<a id="solder"></a>

## 🪛 到货后哪些要焊

<sub>大部分小模块到货时排针是散装的，焊上才能插面包板。</sub>

| 元件 | 要焊吗 | 说明 |
| --- | :-: | --- |
| 主控板 | ✅ 一般不用 | 乐鑫官方开发板通常出厂已焊好排针（产品页没写明，到货确认一下） |
| 麦克风 | 🔥 要 | 焊排针（Adafruit 页面没写是否附排针，到货确认） |
| 功放 | 🔥 要 | 焊附带的排针；喇叭接口是已焊好的螺丝接线端子 |
| 喇叭 | ✅ 不用 | 线头是 JST PH 2 针插头，和功放的螺丝端子对不上：剪掉插头、剥线后拧进端子即可 |
| 屏幕 | 🔥 要 | 排针是散装的，焊上才能插面包板 |
| 电机驱动 | 🔥 要 | 焊附带的 1×16 排针 |
| 电机 + 编码器 | 🔥 要 | 编码器线一头是插头，另一头是 28 AWG 散线，要焊到排针上才能插面包板。电机电源也走这根线：红 M1、黑 M2，所以第 3 关让电机空转就要用到它 |
| 5 V 降压 | 🔥 要 | 焊附带的 5 针排针，或者直接焊输入 / 输出线 |
| 电池 | 🔥 要 | 电池是 Deans（T 型）插头，要把对应的公头焊到电源线上 |
| 电容、开关、接头 | 🔥 要 | 装车时焊到电源线上 |
| 陀螺仪（可选） | ✅ 不用 | 用 STEMMA QT 线免焊连接（线要另买，约 $1） |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="tools.zh.md">← 🧰 工具</a> &nbsp;·&nbsp; <a href="README.zh.md">🛒 采购清单</a> &nbsp;·&nbsp; <a href="../plan/1.5-checkout.zh.md">🗺️ 检查站 · 验货 →</a></sub></p>
