<!-- journal/ — Daily log and debugging notes -->

<p align="right"><a href="README.zh.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.md) › 📅 Journal</sub>

<img src="img/cover.en.svg" alt="Journal journal/: a few lines a day, one page a week" width="100%">

## 🔁 Three steps a day

<img src="img/daily-loop.en.svg" alt="Three steps a day: file it, log it, push it" width="100%">

## 📦 Step 1: Where things go

| What I did today | Where it goes | Also update |
| --- | --- | --- |
| 🐱 Wrote code for the car | [`firmware/`](../firmware/README.md) or [`server/`](../server/README.md) | Tick the current level in [`plan/`](../plan/README.md) |
| 🧵 Wired things up, changed pins | [`hardware/wiring/`](../hardware/wiring/README.md) | |
| 🛒 Placed an order, got a delivery | [`bom/orders.md`](../bom/orders.md) | |
| 🐛 Hit a pitfall worth writing up | New note in [`pitfalls/`](pitfalls/README.md) | Add a row to its index table |
| 📷 Took photos | `img/` in that month's folder | Embed them in that day's entry |
| 📚 Learned a new topic | `notes/` and `code/` of the matching course in [`study/`](../study/README.md) | Tick it on the course page |
| 🧩 Solved a problem | [`study/leetcode/`](../study/leetcode/README.md) | Add a row to the log table |

## ✍️ Step 2: Log it

| | Rule |
| --- | --- |
| 📄 One file per week | `journal/year-month/monday-date_sunday-date.md` (Chinese copy: `.zh.md`), e.g. [`2026-11/11-30_12-06.md`](2026-11/11-30_12-06.md) |
| 📁 Which month folder | Whichever month the Monday falls in |
| 🆕 New week | Copy [`TEMPLATE.md`](TEMPLATE.md) |
| ✏️ What to write each day | What I did, where I got stuck, what's next. A few lines is enough; skip days with nothing done |

## 🚀 Step 3: Push it

```bash
git add .
git commit -m "Daily log: Dec 8, soldered mic headers"
git push
```

<a id="wall"></a>

## 🧱 Streak wall

<sub>🐱 car work · 📚 study · 🧩 LeetCode · 🛒 shopping · 🎨 docs · · nothing logged. Fill in daily, or once every Sunday.</sub>

| Week | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Week in one line |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| [12-21 → 12-27](2026-12/12-21_12-27.md) | 🛒 | 🛒 | 🛒 | | | | | In progress: main board shipped, lost parts re-sent, battery now 6×AA |
| [12-14 → 12-20](2026-12/12-14_12-20.md) | · | · | 🛒 | · | · | 🛒 | · | Main board now from Adafruit; one package lost |
| [12-07 → 12-13](2026-12/12-07_12-13.md) | · | 🛒 | 🛒 | 🎨 | 🛒 | 🛒 | · | Motors and jumper wires arrived; repo made bilingual |
| [11-30 → 12-06](2026-11/11-30_12-06.md) | · | 🛒 | · | 🛒 | 🛒 | · | 🎨 | All first-batch parts ordered; repo redesigned |
| [11-23 → 11-29](2026-11/11-23_11-29.md) | · | · | 🎨 | 📚 | 📚 | · | · | Repo created, settled on the car, started C Basics |

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="pitfalls/README.md">🐛 Pitfalls →</a></sub></p>
