<!-- journal/ — Daily log and debugging notes -->

<p align="right"><a href="README.md"><img src="../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../README.en.md) › 📅 Journal</sub>

<img src="img/cover.en.svg" alt="Journal journal/: a few lines a day, one page a week" width="100%">

## 🔁 Three steps a day

<img src="img/daily-loop.en.svg" alt="Three steps a day: file it, log it, push it" width="100%">

## 📦 Step 1: Where things go

| What I did today | Where it goes | Also update |
| --- | --- | --- |
| 🐱 Wrote code for the car | [`firmware/`](../firmware/README.en.md) or [`server/`](../server/README.en.md) | Tick the current level in [`plan/`](../plan/README.en.md) |
| 🧵 Wired things up, changed pins | [`hardware/wiring/`](../hardware/wiring/README.en.md) | |
| 🛒 Placed an order, got a delivery | [`bom/orders.md`](../bom/orders.en.md) | |
| 🐛 Hit a pitfall worth writing up | New note in [`pitfalls/`](pitfalls/README.en.md) | Add a row to its index table |
| 📷 Took photos | `img/` in that month's folder | Embed them in that day's entry |
| 📚 Learned a new topic | `notes/` and `code/` of the matching course in [`study/`](../study/README.en.md) | Tick it on the course page |
| 🧩 Solved a problem | [`study/leetcode/`](../study/leetcode/README.en.md) | Add a row to the log table |

## ✍️ Step 2: Log it

| | Rule |
| --- | --- |
| 📄 One file per week | `journal/year-month/monday-date_sunday-date.md`, e.g. [`2026-11/11-30_12-06.md`](2026-11/11-30_12-06.en.md) |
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
| [11-30 → 12-06](2026-11/11-30_12-06.en.md) | · | 🛒 | · | 🛒 | 🛒 | · | 🎨 | All first-batch parts ordered; repo redesigned |
| [11-23 → 11-29](2026-11/11-23_11-29.en.md) | · | · | 🎨 | 📚 | 📚 | · | · | Repo created, settled on the car, started C Basics |

<img src="../assets/deco/divider-tracks.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../README.en.md">← 🏠 Home</a> &nbsp;·&nbsp; <a href="pitfalls/README.en.md">🐛 Pitfalls →</a></sub></p>
