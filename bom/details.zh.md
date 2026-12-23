<p align="right"><a href="details.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🛒 采购清单](README.zh.md) › 📝 细节</sub>

# 📝 细节：要查的时候再看

> 清单那一页只说「买什么、多少钱、干嘛用」。型号的细枝末节、踩过的缺货坑、到货后要做的事，都收在这里。

[下单前注意](#notice) · [为什么屏幕换成 2.0 寸](#screen) · [为什么电池换成 6 节 AA](#battery) · [型号小字](#fine) · [到货后哪些要焊](#solder)

<a id="notice"></a>

## ⚠️ 下单前注意

| | 注意什么 | 怎么办 |
| :-: | --- | --- |
| 🎤 | 麦克风 ICS-43434 **已被 Adafruit 标为停产**，目前还有库存 | 买不到就换 Adafruit SPH0645（#3421），接线和用法基本一样 |
| 🧠 | 主控用 WROOM-2 版 `ESP32-S3-DevKitC-1`（Adafruit #5364） | 别买第三方杂牌板。原定的 N16R8 缺货，2026-12-16 换成这块。它的 GPIO47、48 是 1.8 V（[乐鑫 WROOM-2 数据手册](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-2_datasheet_en.pdf)），所以屏幕 MOSI 改接 GPIO39，见[接线表](../hardware/wiring/README.zh.md)；烧小智时也要改两处，见[验货](../plan/1.5-checkout.zh.md#flash) |
| 🔌 | 这块主控是 **Micro-USB** 口 | 要一根能传数据的 Micro-USB 线 |
| 🔋 | 电池要买**镍氢充电 AA**，不要用碱性 AA 或 1.5 V 锂 AA | 碱性内阻大，电机启动时电压掉得多，见[为什么换成 6 节 AA](#battery) |
| 🧯 | 镍氢电池安全 | 用配套的镍氢充电器，6 节一起换、一起充，正负极别装反、别短路 |

<details>
<summary>🧠 <b>主控为什么从 N16R8 换成 WROOM-2 版</b></summary>

- 原定的 N8R8 已停产，外接天线的 1U-N8R8 在 DigiKey 缺货到 2027-02。
- 后来定了 N16R8，乐鑫官方新款：3.3 V、板载天线、16 MB Flash + 8 MB PSRAM。2026-12-04 Mouser 现货 0，在途 91 块预计 12-10，所以是预订；12-16 又推到 2027-03-01，于是换板。
- 备选一：Waveshare `ESP32-S3-DEV-KIT-N16R8-M`（$10.99，和 DevKitC-1 引脚兼容、USB-C，但只能从深圳发，运费贵）。
- 备选二：Adafruit Metro ESP32-S3 #5500（$24.95，有现货，但不能直接插面包板，小智要自己改引脚配置）。
- **最后选的**（2026-12-16 已下单）：Adafruit `ESP32-S3-DevKitC-1` WROOM-2 #5364（乐鑫官方板，32 MB Flash，$19.95 有现货，Micro-USB）。PSRAM 页面标题写 16 MB、正文写 8 MB，没核实。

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

<a id="battery"></a>

## 🔋 为什么电池换成 6 节 AA

<sub>2026-12-21 改的。原定 Gens ace 2S 7.4 V 锂电池，加 ISDT 608AC 充电器和防爆袋。下面除了标来源的，都是估算，没实测。</sub>

| | 6 节镍氢 AA | 原定的 2S 锂电池 |
| --- | --- | --- |
| 电压 | 7.2 V | 7.4 V |
| 重量 | 约 215 g：[电池](https://manualmachine.com/panasonic/eneloopaa/24864319-datasheet) 162 g + [电池盒](https://pololu.com/product/1771/specs) 53 g | [64 g](https://amainhobbies.com/gens-ace-2s-lipo-battery-45c-7.4v-1000mah-gea2s100045d/p1336215) |
| 能量 | 约 14.4 Wh | 约 7.4 Wh |
| 价钱 | 约 $39 | 约 $88 |
| 充电 | 镍氢 AA 充电器 | 专用平衡充电器，要有人看着 |

**电机带得动吗**：按整车 700 g 算（实际估约 500 g），平地每个电机约 0.03 kg·cm，爬 10° 坡约 0.13 kg·cm。电机[效率最高点](https://www.pololu.com/product/5160/specs)是 0.15 kg·cm，堵转 0.86 kg·cm。余量够。

**为什么不用碱性 AA**：新电池每节内阻[150–300 mΩ](https://data.energizer.com/pdfs/E91_Max_NA.pdf)，镍氢约 [25 mΩ](https://manualmachine.com/panasonic/eneloopaa/24864319-datasheet)。电机启动时碱性掉压多，主控容易重启。

**以后想减重**：可以换回 2S 锂电池，电压接近，降压和电机驱动不用换，要另买平衡充电器和防爆袋。

<a id="fine"></a>

## 🔎 型号小字

| 元件 | 小字 |
| --- | --- |
| 主控板 | Adafruit #5364，模组 ESP32-S3-WROOM-2，32 MB Flash；PSRAM 大小没核实 |
| 屏幕 | Adafruit #4311，驱动 ST7789，SPI；59.2 × 35.5 × 3.7 mm，13.5 g；Mouser 货号 485-4311 |
| 电机 | Pololu #5160：50:1 Micro Metal Gearmotor HP 6V，12 CPR 编码器（后接口） |
| 编码器线 | Pololu #4763，一头是插头，另一头是散线 |
| 电机支架 | Pololu #989，黑色一对，带 4 套 #2-56 螺丝螺母；32 mm 轮子不是内凹轮毂，用普通款即可 |
| 电池 | Panasonic eneloop AA，镍氢，1.2 V 2000 mAh，每节约 27 g；6 节串联 7.2 V |
| 电池盒 | Pololu #1771，72 × 96 × 19 mm，53 g，带开关，引线 24 AWG、15 cm，线头已剥皮 |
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
| 电池盒 | 🔥 要 | 两根引线焊到电源线上；电池本身不焊 |
| 电容 | 🔥 要 | 装车时焊到电源线上 |
| 陀螺仪（可选） | ✅ 不用 | 用 STEMMA QT 线免焊连接（线要另买，约 $1） |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="tools.zh.md">← 🧰 工具</a> &nbsp;·&nbsp; <a href="README.zh.md">🛒 采购清单</a> &nbsp;·&nbsp; <a href="../plan/1.5-checkout.zh.md">🗺️ 检查站 · 验货 →</a></sub></p>
