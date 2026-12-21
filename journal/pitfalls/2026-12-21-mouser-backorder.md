<p align="right"><a href="2026-12-21-mouser-backorder.zh.md"><img src="../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.md) › [📅 Journal](../README.md) › [🐛 Pitfalls](README.md) › Backordered main board kept slipping</sub>

# Backordered main board kept slipping

`🗓️ 2026-12-04 → 12-21` · `🚦 Before Level 1 (buying parts)` · `🧩 Main board`

## 😵 Symptom

| Date | Main board ship date on the Mouser order page |
| :-: | --- |
| 12-04 | At ordering, expected to ship 12-11 (incoming stock, so a backorder) |
| 12-11 | Changed to "Will Advise" (no date) |
| 12-15 | A new line appeared: "Expediting in Process" |
| 12-16 | Changed to **2027-03-01** (Production in Process) |

- The order was set to "ship complete", so the in-stock screen was held back too.
- Emailed orders@mouser.com on 12-09 and 12-12; no reply to either.

## 🔍 Diagnosis

- The cause is supply: Mouser had none of this Espressif board and had to wait for the maker to produce more. Nothing we could change.
- The order page only has "Reorder / Export / Print" — **no cancel or edit button**, so changes need a phone call or email.

## 🛠️ Fix

- On 12-16, re-bought the main board #5364 (WROOM-2 version, in stock) and screen #4311 at Adafruit.
- The whole Mouser order is to be cancelled by phone. On 12-17 Mouser emailed asking whether to ship available stock — **don't click it**, or the screen would be a duplicate.
- The cost of switching boards: on WROOM-2, GPIO47 and 48 are 1.8 V, so the screen's MOSI must move to another pin — see [bom details](../../bom/details.md#notice).

**How to avoid it next time**

| | What to do |
| :-: | --- |
| 1 | Buy key parts **in stock** when possible; "incoming stock" backorder dates are unreliable |
| 2 | Don't put a backorder and in-stock parts in one "ship complete" order — it holds back the in-stock parts |
| 3 | As soon as a backorder date turns into "to be advised", line up a backup instead of just waiting |
