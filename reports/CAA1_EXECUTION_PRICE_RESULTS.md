# CAA1 execution study (signal and 15-minute horizon frozen)
Signals with >= 16 bars of path: 449

| Entry | Fill rate | Mean net / filled trade | Mean net / signal | Total 2020-22 (per signal) | Total 2023-25 | Missed-trade mean (at L) | Adopt? |
|---|---|---|---|---|---|---|---|
| 0 tick better, 1 min | 98.0% | +5.68 | +5.57 | +1104 | +1396 | +15.98 | - |
| 0 tick better, 2 min | 98.2% | +5.75 | +5.65 | +1104 | +1432 | +13.49 | no |
| 1 tick better, 1 min | 96.4% | +6.16 | +5.94 | +1226 | +1441 | +5.40 | YES |
| 1 tick better, 2 min | 97.1% | +6.18 | +6.00 | +1217 | +1477 | +4.55 | YES |
| 2 tick better, 1 min | 94.4% | +6.23 | +5.89 | +1173 | +1470 | +8.53 | YES |
| 2 tick better, 2 min | 96.0% | +6.28 | +6.03 | +1170 | +1538 | +8.48 | YES |
| 4 tick better, 1 min | 91.5% | +6.51 | +5.96 | +1107 | +1568 | +10.01 | YES |
| 4 tick better, 2 min | 93.8% | +6.38 | +5.98 | +1108 | +1577 | +13.57 | YES |

X1 passive-limit exit at minute 14 (+1 tick), fallback market at 15: exit-limit fill rate 95% | totals 2020-22 +964 / 2023-25 +1451 vs base +1104 / +1396
