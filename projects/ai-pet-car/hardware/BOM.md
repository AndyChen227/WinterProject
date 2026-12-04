<sub>[🏠 首页](../../../README.md) › [🛠️ 项目](../../README.md) › [🐱 AI 电子宠物小车](../README.md) › [🔌 硬件](README.md) › 🛒 元件清单</sub>

<img src="../media/art/mascot-love.svg" width="90" align="right">

# 🛒 元件清单（BOM）

> 做小车要买什么、在哪买、花多少钱，到货后哪些要自己焊。

价格是 **下单前在官网 / 授权店查到的单价（美元，不含税和运费，2026-11-26 到 12-04 查的）**，标「约」的是还没核实的估价，下单前以页面为准。选型原则：优先大牌、质量有保证，不为省钱买来路不明的模块。

| 💰 花多少 | 🛒 买什么 | 🧾 怎么买 | 🪛 到货后 |
| --- | --- | --- | --- |
| [预算](#budget) | [第一批：桌面阶段](#batch1)<br>[第二批：装车阶段](#batch2)<br>[可选：让它更像宠物](#optional)<br>[工具与耗材](#tools) | [下单前注意](#notice)<br>[下单进度](#order) | [哪些要自己焊](#solder) |

**📍 采购进度（2026-12-04）**：第一批已全部下单，只差一根 Micro-USB 线（主控到货后在 Amazon 买）；第二批做到 L3 快结束时再买；焊接工具先不买，等问完学校能不能焊。详见 [下单进度](#order)。

<a id="budget"></a>

## 💰 预算

| 方案 | 合计 | 含税运费按此准备 |
| --- | --: | --: |
| 🏫 元件 + 基础工具，焊接去学校 MILL 免费做 | 约 $320 | $365 |
| 🏠 元件 + 基础工具 + 自己买一套焊接工具 | 约 $535 | $600 |

可选传感器另加约 $33。元件分两批买：第一批是 L0–L3 在桌上要用的（电机在 L2 架空测试）；第二批是 L4 装车才用的，做到 L3 快结束时再下单。

**钱花在哪**

| 项目 | 金额 |
| --- | --: |
| 第一批元件 | 约 $126 |
| 第二批元件 | 约 $155 |
| 基础工具<br><sub>万用表已有，不算在内</sub> | 约 $39 |
| 🏫 **小计（焊接去 MILL）** | **约 $320** |
| 焊接工具（自己买） | 约 $215 |
| 🏠 **小计（自己买焊接工具）** | **约 $535** |
| 可选传感器 | 约 $33 |

工具是一次性投入，以后做别的硬件项目还能接着用。

<a id="batch1"></a>

## 📦 第一批：桌面阶段（约 $126）

| # | 元件 | 型号 | 数量 | 单价 | 在哪买 | 用来干嘛 |
| :-: | --- | --- | :-: | --: | --- | --- |
| 1 | 主控板 | 乐鑫 ESP32-S3-DevKitC-1-N16R8<br><sub>模组 WROOM-1-N16R8：16 MB Flash + 8 MB PSRAM，3.3 V，板载天线；USB 是 Micro-USB</sub> | 1 | $13.24 | [Mouser 356-ESP32S3DKC1N16R8](https://www.mouser.com/en/ProductDetail/Espressif-Systems/ESP32-S3-DevKitC-1-N16R8?qs=LnCj936TGbUBJEUUxFQ%252B%252BQ%3D%3D)<br><sub>2026-12-04 已预订，Mouser 预计 12-11 发货</sub> | 小车的“大脑” |
| 2 | 麦克风 | Adafruit ICS-43434 I2S MEMS 麦克风 | 1 | $8.95 | [Adafruit #6049](https://www.adafruit.com/product/6049) | 听你说话 |
| 3 | 功放 | Adafruit MAX98357A I2S 3 W 功放 | 1 | $5.95 | [Adafruit #3006](https://www.adafruit.com/products/3006) | 推动喇叭 |
| 4 | 喇叭 | Adafruit 带腔体喇叭 3 W 4 Ω | 1 | $3.95 | [Adafruit #3351](https://www.adafruit.com/products/3351) | 说话 |
| 5 | 屏幕 | Adafruit 2.0" 320×240 IPS 屏（驱动 ST7789，SPI，不带触摸）#4311<br><sub>59.2 × 35.5 × 3.7 mm，13.5 g</sub> | 1 | $19.95 | [Adafruit #4311](https://www.adafruit.com/product/4311)<br><sub>2026-12-04 和主控一起在 Mouser 下单（485-4311）</sub> | 显示动漫角色的大头照和表情 |
| 6 | 电机驱动 | Pololu TB6612FNG 双路电机驱动板 | 1 | $4.95 | [Pololu #713](https://www.pololu.com/product/713) | 控制两个电机 |
| 7 | 电机 | Pololu 50:1 Micro Metal Gearmotor HP 6V，带 12 CPR 编码器（后接口） | 2 | $29.95 | [Pololu #5160](https://www.pololu.com/product/5160) | 让轮子转，编码器测转速 |
| 8 | 编码器线 | Pololu 6 芯 JST SH 单头线 30 cm（#4763，另一头是散线） | 2 | $3.00 | [Pololu 编码器线](https://www.pololu.com/category/277/6-pin-jst-sh-style-cables-for-micro-metal-gearmotor-encoders) | 连接电机和编码器 |
| 8a | 电机支架 | Pololu Micro Metal Gearmotor Bracket Pair - Black<br><sub>一对，带 4 套 #2-56 螺丝螺母；32 mm 轮子不是内凹轮毂，用普通款即可；和电机一起买省运费</sub> | 1 对 | $2.95 | [Pololu #989](https://www.pololu.com/product/989) | 把两个电机固定在底盘上 |

第一批小计：约 **$126**

> [!NOTE]
> **为什么屏幕换成 Adafruit 2.0 寸**（2026-12-04 改）
> - 小车重心放在移动上，屏幕只要放一个动漫角色的大头照和表情，小屏更轻、不把车身顶高。原定的 Waveshare 3.5" 触摸屏（ST7796S）只能从深圳发，运费 $35 以上。
> - **小智固件有现成选项** `ST7789 240*320`（还是它的默认值），乐鑫 ESP-IDF 和 LVGL 也都有 ST7789 驱动，新手最好上手。
> - **IPS** 屏，侧面看颜色不发白；Adafruit 美国本土发货，2026-12-04 有现货。
> - 不带触摸。想要“摸摸头”就用可选清单里的电容触摸模块，贴在车壳上。
> - 对比过的同类小屏（都是 Adafruit、小智都有现成选项）：1.54" 240×240 #3787、1.69" 280×240 圆角 #5206、1.28" 圆屏 GC9A01 #6178。

<a id="batch2"></a>

## 🚗 第二批：装车阶段（约 $155）

| # | 元件 | 型号 | 数量 | 单价 | 在哪买 | 用来干嘛 |
| :-: | --- | --- | :-: | --: | --- | --- |
| 9 | 轮子 | Pololu Wheel 32×7 mm（一对） | 1 对 | $4.45 | [Pololu #1087](https://www.pololu.com/product/1087) | 驱动轮 |
| 10 | 万向球 | Pololu Ball Caster 3/8" 金属球 | 1 | $2.95 | [Pololu #951](https://www.pololu.com/product/951) | 第三个支点 |
| 11 | 电池 | Gens ace 2S 7.4 V 1000 mAh 45C 锂聚合物电池 | 1 | $13.19 | [GensTattu](https://genstattu.com/gens-ace-2s-1000mah-45c-lipo-battery-pack-with-deans-plug/) | 整车供电 |
| 12 | 充电器 | ISDT 608AC 平衡充电器 | 1 | $64.99 | [GetFPV](https://www.getfpv.com/isdt-608ac-smart-battery-charger-ac-50w-dc-200w-8a-w-detachable-power-supply.html) | 安全地给锂电池充电 |
| 13 | 防爆袋 | 锂电池防爆袋 | 1 | 约 $10 | GetFPV / 航模店 | 充电和存放电池 |
| 14 | 5 V 降压 | Pololu D24V50F5（5 V 5 A） | 1 | $32.95 | [Pololu #2851](https://www.pololu.com/product/2851) | 电池电压 → 5 V 给主控和功放 |
| 15 | 电容、开关、接头 | Panasonic / Nichicon 电解电容 470 µF、100 µF，船型开关，XT30 / Deans 接头 | 若干 | 约 $15 | DigiKey / Mouser | 稳压、总开关、接电池 |
| 16 | 底盘 | 亚克力板 / 3D 打印 + 铜柱螺丝 | 1 | 约 $10 | 学校 makerspace / 自己做 | 把所有东西固定在一起 |

第二批小计：约 **$155**

<a id="optional"></a>

## ✨ 可选：让它更像宠物（约 $33）

| 元件 | 型号 | 单价 | 在哪买 | 用来干嘛 |
| --- | --- | --: | --- | --- |
| 陀螺仪 | Adafruit LSM6DSOX 6 轴 IMU | $11.95 | [Adafruit #4438](https://www.adafruit.com/products/4438) | 知道自己被拿起来、摔倒 |
| 测距 | Adafruit VL53L0X 激光测距 | 约 $15 | Adafruit | 前面有障碍就停 |
| 触摸 | Adafruit 电容触摸模块 | 约 $6 | Adafruit | 摸摸头有反应 |

<a id="tools"></a>

## 🧰 工具与耗材

做这个项目之前手边什么工具都没有也没关系，下面分成两组。

### 🔧 基础工具（必买，约 $39）

不管焊不焊，这些都会天天用到。万用表已经有了，没算进这 $39。

| 工具 | 型号 | 数量 | 单价 | 在哪买 | 用来干嘛 |
| --- | --- | :-: | --: | --- | --- |
| 面包板 | Adafruit 全尺寸 830 孔 | 1 | $5.95 | [Adafruit #239](https://www.adafruit.com/product/239) | 不焊接就能把模块插在一起测试 |
| 跳线 | Adafruit 公对公跳线 #758（40 根 × 150 mm，2026-12-03 已买） | 2 包 | $3.95 | [DigiKey 1528-1154-ND](https://www.digikey.com/en/products/detail/adafruit-industries-llc/758/5353614)<br><sub>Adafruit 官网缺货，同款走 DigiKey</sub> | 面包板上连线 |
| USB 数据线 | USB-A 转 Micro-B，能传数据的<br><sub>乐鑫 N16R8 是 Micro-USB 口；手上的 Type-C 线插不上</sub> | 1 | 约 $3 | Amazon，主控到货后再买<br><sub>买大牌官方店的，写明能传数据；参考价 [Adafruit #592](https://www.adafruit.com/product/592) $2.95</sub> | 烧录程序、看串口日志 |
| 万用表 | 已有一个<br><sub>原推荐 Fluke 106（$78.47，[Home&nbsp;Depot](https://www.homedepot.com/p/341461783)）</sub> | 1 | 已有 | ✅ 不用买 | 量电压、通断、电机电流，排查硬件问题全靠它 |
| 斜口钳 | Hakko CHP-170（2026-12-03 已买） | 1 | $7.30 | [DigiKey 1691-1037-ND](https://www.digikey.com/en/products/result?keywords=1691-1037-ND) | 剪线、剪掉多余的引脚 |
| 剥线钳 | Jonard JIC-2030（20–30 AWG 细线，定尺孔不用调）<br><sub>原定的 Klein 11057 在 DigiKey 已涨到 $31.45。第一批先不买：L2 接编码器线时再买，或去 MILL 借</sub> | 1 | $14.44 | [DigiKey K604-ND](https://www.digikey.com/en/products/detail/jonard-tools/JIC-2030/2308356) | 剥细导线的皮 |

> [!TIP]
> USB 线一定要能传数据。有些线只能充电，插上电脑认不出开发板，排查半天才发现是线的问题。

### 🔥 焊接工具（约 $215，先不买）

| 工具 | 型号 | 数量 | 单价 | 在哪买 | 用来干嘛 |
| --- | --- | :-: | --: | --- | --- |
| 电烙铁 | Hakko FX-888DX 恒温焊台（含烙铁架、海绵、清洁丝、T18-D16 刀头） | 1 | $129.95 | [SparkFun](https://www.sparkfun.com/hakko-fx-888dx-soldering-station.html) | 焊排针、焊线 |
| 焊锡丝 | Kester 63/37 含松香芯，0.031"（0.8 mm），1 lb | 1 | $63.23 | [TEquipment](https://www.tequipment.net/Kester/24-6337-0027/Solder-Wire/?b=y) | 63/37 有铅焊锡最好上手，一卷够用好几年 |
| 吸锡带 | Adafruit 1.5 mm × 1.5 m | 1 | $3.50 | [Adafruit #149](https://www.adafruit.com/product/149) | 焊错了把锡吸掉 |
| 助焊剂笔 | Kester 951 | 1 | 约 $10 | DigiKey / Amazon | 让焊锡更好流动，焊点更亮 |
| 护目镜 | 任意 ANSI Z87.1 认证款 | 1 | 约 $8 | 五金店 / Amazon | 剪引脚、焊接时防止东西弹进眼睛 |
| 练习板 | Adafruit Perma-Proto Mint Tin 尺寸 #723（2026-12-03 已买） | 1 | $5.95 | [Adafruit #723](https://www.adafruit.com/product/723) | 第一次焊接先在这上面练手 |
| 排针 | Adafruit 彩色 36 针排针 10 根装 #4154（2026-12-03 已买） | 1 | $4.95 | [Adafruit #4154](https://www.adafruit.com/product/4154) | 练习焊排针，也是备用排针 |

> [!NOTE]
> **焊接工具先不买**：2026-12 这周和下周先去问学校能不能焊（MILL makerspace、ECE 教学实验室），问清楚再决定要不要自己买。MILL（CoMotion 管理）有焊台，学生完成安全培训后免费使用（[UW ECE](https://ece.uw.edu/entrepreneurship/makerspace-accelerating-innovation)、[UW 工学院介绍](https://engr.washington.edu/news/article/2019-01-03/meet-the-mill)）。能用的话，第一批元件到货后把所有排针一次性去那里焊完，桌面阶段就不需要自己的烙铁了。**未核实**：寒假期间 MILL 的开放时间，以及那里是否提供焊锡等耗材。

> [!WARNING]
> 有铅焊锡焊完要洗手，焊的时候开窗或开风扇，不要在吃东西的桌子上焊。

<a id="notice"></a>

## ⚠️ 下单前注意

> [!WARNING]
> - **麦克风 ICS-43434 已被 Adafruit 标为停产**，目前还有库存，建议第一批尽早买；买不到就换 Adafruit SPH0645（#3421，接线和用法基本一样）。
> - **主控板用 Mouser 预订的乐鑫 `ESP32-S3-DevKitC-1-N16R8`**：原定的 N8R8 已停产，外接天线的 1U-N8R8 在 DigiKey 缺货到 2027-02。N16R8 是乐鑫官方新款，3.3 V、板载天线，Flash 16 MB。2026-12-04 Mouser 现货 0，在途 91 块预计 12-10，可以先预订。
>   - 它的 USB 是 Micro-USB，要一根能传数据的 Micro-USB 线（第 USB 数据线那一行）。
>   - 备选：Waveshare `ESP32-S3-DEV-KIT-N16R8-M`（$10.99，和 DevKitC-1 引脚兼容、USB-C，但只能从深圳发，运费贵）；Adafruit Metro ESP32-S3 #5500（$24.95，有现货，但不能直接插面包板，小智要自己改引脚配置）。
>   - 认准型号，**别买成 N16R8V**（1.8 V 的 WROOM-2 版本），也别买第三方杂牌板。
> - **电池接头**：Gens ace 这款默认是 Deans（T 型）接头，买对应的公头，或者换成 XT30 版本，和第 15 项保持一致。
> - **锂电池安全**：只用平衡充电器充电，充电时放防爆袋里、有人看着，鼓包的电池不要再用。

<a id="order"></a>

## 🧾 下单进度

同一家店的东西凑一单，省运费。每下一单，就把那一行最前面的方块改掉：

| | # | 在哪买 | 买什么 |
| :-: | :-: | --- | --- |
| 🟨 | 1 | **Adafruit** | 麦克风、功放、喇叭、面包板，加焊接练习用的 Perma-Proto #723 和排针 #4154<br><sub>2026-12-03 下单，实付 $47.71（含运费 $7.46、税 $4.55）。跳线 Adafruit 缺货，改在 DigiKey 买</sub> |
| 🟨 | 2 | **Pololu** | 第一批：电机驱动、电机 ×2、编码器线 ×2、电机支架<br><sub>2026-12-03 下单，实付 $88.72（含运费 $6.45、税 $8.47）</sub><br>第二批（L3 快结束时，还没买）：轮子、万向球、降压模块 |
| 🟨 | 3 | **DigiKey** | 第一批：跳线 ×2、斜口钳<br><sub>2026-12-03 下单，商品小计 $15.20</sub><br>之后：剥线钳（L2 接编码器线时），第二批再加电容、开关、接头、助焊剂笔 |
| 🟨 | 4 | **Mouser** | 主控 N16R8 ×1（预订）+ 屏幕 Adafruit #4311 ×1<br><sub>2026-12-04 下单，实付 $46.08（含运费 $8.49、税 $4.40）。屏幕有现货，但整单等主控到齐一起发，预计 12-11 发货，UPS Ground</sub> |
| ⬜ | 5 | **Amazon** | Micro-USB 数据线<br><sub>没加进 Mouser 那单，主控到货后再买</sub> |
| ⬜ | 6 | **航模店（GetFPV / GensTattu）** | 第二批：电池、充电器、防爆袋 |
| ⬜ | 7 | **其他** | 焊台（SparkFun）、焊锡（TEquipment）<br><sub>先不买，等问完学校能不能焊</sub> |

<sub>⬜ 没下单 · 🟨 已下单 · ✅ 已到货。万用表已经有了，不用下单。</sub>

<a id="solder"></a>

## 🪛 哪些要自己焊

大部分小模块到货时排针是散装的，需要焊上才能插面包板。

| 元件 | 要不要焊 | 说明 |
| --- | --- | --- |
| 主控板 ESP32-S3-DevKitC-1 | ✅ 一般不用 | 乐鑫官方开发板通常出厂已焊好排针（产品页没写明，到货确认一下） |
| 麦克风 ICS-43434 | 🔥 要 | 焊排针（Adafruit 页面没写是否附排针，到货确认） |
| 功放 MAX98357A | 🔥 要 | 焊附带的排针；喇叭接口是已焊好的螺丝接线端子 |
| 喇叭 | ✅ 不用焊 | 线头是 JST PH 2 针插头，和功放的螺丝端子对不上，剪掉插头、剥线后拧进端子即可 |
| 屏幕 Adafruit 2.0" | 🔥 要 | 排针是散装的（Adafruit 产品图写着 loose header），焊上才能插面包板 |
| 电机驱动 TB6612 | 🔥 要 | 焊附带的 1×16 排针 |
| 电机 + 编码器 | 🔥 要 | 编码器线（#4763）一头是插头，另一头是 28 AWG 散线，要焊到排针上才能插面包板。电机电源也走这根线：红 M1、黑 M2（Pololu #4763 页面），所以 L2 架空转电机就要用到它 |
| 5 V 降压 D24V50F5 | 🔥 要 | 焊附带的 5 针排针，或者直接焊输入 / 输出线 |
| 电池 | 🔥 要 | 电池是 Deans（T 型）插头，要把对应的公头焊到电源线上 |
| 电容、开关、接头 | 🔥 要 | 装车时焊到电源线上 |
| 陀螺仪 LSM6DSOX（可选） | ✅ 不用 | 用 STEMMA QT 线免焊连接（线要另买，约 $1） |

---

<p align="center"><sub><a href="../docs/PLAN.md">← 📝 开发计划</a> &nbsp;·&nbsp; <a href="README.md">🔌 硬件</a> &nbsp;·&nbsp; <a href="../docs/devlog">🐛 调试记录 →</a></sub></p>
