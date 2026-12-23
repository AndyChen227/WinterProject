<!-- bom/ — Parts list: what to buy, price, and purpose -->

<p align="right"><a href="README.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › 🛒 Parts</sub>

<img src="img/cover.en.svg" alt="Parts bom/: what to buy, what it costs, what it's for" width="100%">

<img src="img/parts.en.svg" alt="What to buy: batch 1 for the desktop stage, batch 2 for building the car, optional sensors, basic tools" width="100%">

## 💰 Total cost

<img src="../assets/stickers/buy.en.svg" alt="Shopping time" width="130" align="right">

| What | About |
| --- | --: |
| 📦 [Batch 1](#batch1): for the desk | $133 |
| 🚗 [Batch 2](#batch2): for building the car | $99 |
| 🧰 [Basic tools](tools.md)<br><sub>Already have a multimeter, not counted</sub> | $39 |
| **Total**<br><sub>Soldering done for free at the school's MILL</sub> | **$271**<br><sub>Budgeting $310 with tax and shipping</sub> |
| 🔥 If I buy my own [soldering tools](tools.md#solder-tools) | +$215<br><sub>$486 total, budgeting $545</sub> |
| ✨ [Optional sensors](#optional) | +$33 |

<sub>Unit prices were checked on official sites or authorized stores before ordering (USD, before tax and shipping, checked 2026-11-26 to 12-04; the battery items on 12-21). Prices marked "~" are unverified estimates.</sub>

<a id="batch1"></a>

## 📦 Batch 1: desktop stage

<sub>Everything needed on the breadboard for Levels 1–6 (the motors just spin freely in Level 3). **All ordered**: Pololu and DigiKey have arrived; the first Adafruit order was lost, so the mic and amp are being re-sent and the out-of-stock speaker has to be bought again; the main board and screen were re-ordered at Adafruit on 12-16 and shipped 12-22 — see the [🧾 order log](orders.md) for progress.</sub>

| Part | What it's for | Model | Unit price | Qty |
| --- | --- | --- | --: | :-: |
| Main board | The car's "brain" | [Espressif ESP32-S3-DevKitC-1 (WROOM-2), Adafruit #5364](https://www.adafruit.com/product/5364) | $19.95 | 1 |
| Microphone | Hears you talk | [Adafruit ICS-43434 #6049](https://www.adafruit.com/product/6049) | $8.95 | 1 |
| Amplifier | Drives the speaker | [Adafruit MAX98357A #3006](https://www.adafruit.com/products/3006) | $5.95 | 1 |
| Speaker | Talks | [Adafruit enclosed speaker 3 W 4 Ω #3351](https://www.adafruit.com/products/3351) | $3.95 | 1 |
| Screen | Shows the anime character's portrait and expressions | [Adafruit 2.0" 320×240 IPS #4311](https://www.adafruit.com/product/4311) | $19.95 | 1 |
| Motor driver | Controls the two motors | [Pololu TB6612FNG #713](https://www.pololu.com/product/713) | $4.95 | 1 |
| Motor | Turns the wheels; encoder measures speed | [Pololu 50:1 micro metal gearmotor with encoder #5160](https://www.pololu.com/product/5160) | $29.95 | 2 |
| Encoder cable | Connects motor and encoder | [Pololu 6-pin JST SH cable 30 cm #4763](https://www.pololu.com/category/277/6-pin-jst-sh-style-cables-for-micro-metal-gearmotor-encoders) | $3.00 | 2 |
| Motor bracket | Holds both motors on the chassis | [Pololu motor bracket #989](https://www.pololu.com/product/989) | $2.95 | 1 pair |
| | | | **~$133** | |

<a id="batch2"></a>

## 🚗 Batch 2: building the car

<sub>Only needed for Level 7 when the car gets built. **Order near the end of Level 5.** On 2026-12-21 the battery changed from LiPo to 6×AA — [why](details.md#battery).</sub>

| Part | What it's for | Model | Unit price | Qty |
| --- | --- | --- | --: | :-: |
| Wheels | Drive wheels | [Pololu 32×7 mm wheels #1087](https://www.pololu.com/product/1087) | $4.45 | 1 pair |
| Ball caster | Third point of support | [Pololu 3/8" metal ball caster #951](https://www.pololu.com/product/951) | $2.95 | 1 |
| Batteries + charger | Power the whole car, rechargeable | [eneloop AA NiMH 4-pack with charger K-KJ17MCA4BA](https://www.bhphotovideo.com/c/product/1047698-REG/panasonic_k_kj17mca4ba_eneloop_4_place_charger_4.html) | $17.99 | 1 |
| Batteries (4 more) | The car uses 6, leaving 2 spares | [eneloop AA NiMH 4-pack BK-3MCCA4BA](https://www.bhphotovideo.com/c/product/1047689-REG/panasonic_bk_3mcca4ba_eneloop_aa_4_pack_2100.html) | ~$15 | 1 |
| Battery box | Holds 6×AA, with a built-in main switch | [Pololu 6-AA holder with switch #1771](https://www.pololu.com/product/1771) | $5.69 | 1 |
| 5 V regulator | Battery voltage → 5 V for the main board and amp | [Pololu D24V50F5 #2851](https://www.pololu.com/product/2851) | $32.95 | 1 |
| Capacitors, wire | Smoothing, battery hookup | 470 µF and 100 µF electrolytic caps (rated 16 V or more), red and black wire | ~$10 | Several |
| Chassis | Holds everything together | Acrylic plate or 3D print + brass standoffs and screws | ~$10 | 1 |
| | | | **~$99** | |

<a id="optional"></a>

## ✨ Optional: make it more pet-like

| Part | What it's for | Model | Unit price |
| --- | --- | --- | --: |
| IMU (gyroscope) | Knows when it's picked up or tips over | [Adafruit LSM6DSOX #4438](https://www.adafruit.com/products/4438) | $11.95 |
| Distance sensor | Stops when something's in front | Adafruit VL53L0X | ~$15 |
| Touch | Reacts to a head pat | Adafruit capacitive touch module | ~$6 |
| | | | **~$33** |

## 📚 Three more pages

| | Want to know | Go to |
| :-: | --- | --- |
| 🧾 | What's ordered, what it cost, what's arrived | [orders.md](orders.md) |
| 🧰 | Which tools I need, and whether to buy soldering tools | [tools.md](tools.md) |
| 📝 | Why these models, what to watch before ordering, what needs soldering on arrival | [details.md](details.md) |

<img src="../assets/deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="orders.md">🧾 Order log →</a></sub></p>
