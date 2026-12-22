<!-- bom/ — Parts list: what to buy, price, and purpose -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<sub>[🏠 首页](../README.zh.md) › 🛒 采购清单</sub>

<img src="img/cover.svg" alt="采购清单 bom/：买什么、多少钱、干嘛用" width="100%">

<img src="img/parts.svg" alt="要买的东西：第一批桌面阶段，第二批装车阶段，可选传感器，基础工具" width="100%">

## 💰 一共多少钱

<img src="../assets/stickers/buy.svg" alt="买买买" width="130" align="right">

| 买什么 | 大约 |
| --- | --: |
| 📦 [第一批](#batch1)：在桌上用的 | $126 |
| 🚗 [第二批](#batch2)：装车用的 | $99 |
| 🧰 [基础工具](tools.zh.md)<br><sub>万用表已经有了，没算</sub> | $39 |
| **合计**<br><sub>焊接去学校 MILL 免费做</sub> | **$264**<br><sub>含税和运费按 $300 准备</sub> |
| 🔥 如果自己买一套[焊接工具](tools.zh.md#solder-tools) | +$215<br><sub>合计 $479，按 $540 准备</sub> |
| ✨ [可选传感器](#optional) | +$33 |

<sub>单价是下单前在官网或授权店查到的（美元，不含税和运费，2026-11-26 到 12-04 查的，电池那几样是 12-21 查的），标「约」的是还没核实的估价。</sub>

<a id="batch1"></a>

## 📦 第一批：桌面阶段

<sub>第 1–6 关在面包板上要用的（电机在第 3 关先空转）。**已全部下单**，除了 Mouser 那单（主控推到 2027-03，打算改买 Adafruit #5364）都已到货，进度看 [🧾 下单记录](orders.zh.md)。</sub>

| 元件 | 用来干嘛 | 型号 | 单价 | 数量 |
| --- | --- | --- | --: | :-: |
| 主控板 | 小车的「大脑」 | [乐鑫 ESP32-S3-DevKitC-1-N16R8](https://www.mouser.com/en/ProductDetail/Espressif-Systems/ESP32-S3-DevKitC-1-N16R8?qs=LnCj936TGbUBJEUUxFQ%252B%252BQ%3D%3D) | $13.24 | 1 |
| 麦克风 | 听你说话 | [Adafruit ICS-43434 #6049](https://www.adafruit.com/product/6049) | $8.95 | 1 |
| 功放 | 推动喇叭 | [Adafruit MAX98357A #3006](https://www.adafruit.com/products/3006) | $5.95 | 1 |
| 喇叭 | 说话 | [Adafruit 带腔体喇叭 3 W 4 Ω #3351](https://www.adafruit.com/products/3351) | $3.95 | 1 |
| 屏幕 | 显示动漫角色的大头照和表情 | [Adafruit 2.0" 320×240 IPS #4311](https://www.adafruit.com/product/4311) | $19.95 | 1 |
| 电机驱动 | 控制两个电机 | [Pololu TB6612FNG #713](https://www.pololu.com/product/713) | $4.95 | 1 |
| 电机 | 让轮子转，编码器测转速 | [Pololu 50:1 微型减速电机，带编码器 #5160](https://www.pololu.com/product/5160) | $29.95 | 2 |
| 编码器线 | 连接电机和编码器 | [Pololu 6 芯 JST SH 线 30 cm #4763](https://www.pololu.com/category/277/6-pin-jst-sh-style-cables-for-micro-metal-gearmotor-encoders) | $3.00 | 2 |
| 电机支架 | 把两个电机固定在底盘上 | [Pololu 电机支架 #989](https://www.pololu.com/product/989) | $2.95 | 1 对 |
| | | | **约 $126** | |

<a id="batch2"></a>

## 🚗 第二批：装车阶段

<sub>第 7 关装车才用，**做到第 5 关快结束时再下单**。电池 2026-12-21 从锂电池改成 6 节 AA，[为什么](details.zh.md#battery)。</sub>

| 元件 | 用来干嘛 | 型号 | 单价 | 数量 |
| --- | --- | --- | --: | :-: |
| 轮子 | 驱动轮 | [Pololu 32×7 mm 轮子 #1087](https://www.pololu.com/product/1087) | $4.45 | 1 对 |
| 万向球 | 第三个支点 | [Pololu 3/8" 金属万向球 #951](https://www.pololu.com/product/951) | $2.95 | 1 |
| 电池 + 充电器 | 整车供电，能反复充 | [eneloop AA 镍氢 4 节 + 充电器套装 K-KJ17MCA4BA](https://www.bhphotovideo.com/c/product/1047698-REG/panasonic_k_kj17mca4ba_eneloop_4_place_charger_4.html) | $17.99 | 1 |
| 电池（再加 4 节） | 车上用 6 节，剩 2 节备用 | [eneloop AA 镍氢 4 节装 BK-3MCCA4BA](https://www.bhphotovideo.com/c/product/1047689-REG/panasonic_bk_3mcca4ba_eneloop_aa_4_pack_2100.html) | 约 $15 | 1 |
| 电池盒 | 装 6 节 AA，自带总开关 | [Pololu 6 节 AA 带开关电池盒 #1771](https://www.pololu.com/product/1771) | $5.69 | 1 |
| 5 V 降压 | 电池电压 → 5 V 给主控和功放 | [Pololu D24V50F5 #2851](https://www.pololu.com/product/2851) | $32.95 | 1 |
| 电容、电线 | 稳压、接电池 | 470 µF 和 100 µF 电解电容（耐压 16 V 以上）、红黑电线 | 约 $10 | 若干 |
| 底盘 | 把所有东西固定在一起 | 亚克力板或 3D 打印 + 铜柱螺丝 | 约 $10 | 1 |
| | | | **约 $99** | |

<a id="optional"></a>

## ✨ 可选：让它更像宠物

| 元件 | 用来干嘛 | 型号 | 单价 |
| --- | --- | --- | --: |
| 陀螺仪 | 知道自己被拿起来、摔倒 | [Adafruit LSM6DSOX #4438](https://www.adafruit.com/products/4438) | $11.95 |
| 测距 | 前面有障碍就停 | Adafruit VL53L0X | 约 $15 |
| 触摸 | 摸摸头有反应 | Adafruit 电容触摸模块 | 约 $6 |
| | | | **约 $33** |

## 📚 还有三页

| | 想知道 | 去哪里 |
| :-: | --- | --- |
| 🧾 | 哪些下单了、花了多少、到货没有 | [orders.md](orders.zh.md) |
| 🧰 | 要哪些工具，焊接工具买不买 | [tools.md](tools.zh.md) |
| 📝 | 为什么选这个型号、下单前注意什么、到货后哪些要焊 | [details.md](details.zh.md) |

<img src="../assets/deco/divider.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.zh.md">← 🏠 首页</a> &nbsp;·&nbsp; <a href="orders.zh.md">🧾 下单记录 →</a></sub></p>
