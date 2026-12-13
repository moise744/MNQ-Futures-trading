# Two-era intraday rule library, results (v23.94)

Pre-registration: `reports/PREREG_TWO_ERA_RULE_LIBRARY_V23_94.md`. Script: `scripts/two_era_rule_library.py`, with a synthetic boundary test passed before the real run. Data: era A USATECH CFD 2012-2019 (2,087 sessions); era B MNQ 2020-2025 (1,490 sessions). Net of costs, 1-minute entry delay. Full table: `reports/two_era_rule_library_results.csv`.

**Result: 0 of 24 rules pass.** Every rule has Holm-adjusted p = 1.0.

| Group | Rules | Net bp per trade (pooled) | Pattern |
|---|---|---|---|
| Breakouts (ORB15/30, prior-day level, midday, inside-day, NR7, gaps) | 1, 2, 7, 9-13 | −3.0 to +1.2 | Mostly negative; signs change across periods |
| Failed-break fades | 3, 8 | +1.9, +0.1 | Inconsistent (rule 3 negative in 2023-25) |
| Time momentum (opening drive, morning→afternoon, last hour) | 4, 5, 6 | +2.0, +1.2, +0.2 | Rule 4 positive in all 4 periods but p .10; rules 5 and 6 negative pre-2020 |
| Trend day | 14 | +1.3 | 2016-19 negative |
| Mean reversion (RSI-2, Bollinger, VWAP stretch, 4-bar fade, shock fade) | 15-18, 20 | −1.0 to −1.8 | **Negative in all 4 periods**: gross about zero, costs win (the "cost floor") |
| Shock follow | 19 | −0.7 | Negative |
| Open reclaim / pop fade | 21, 22 | −7.6, −1.2 | Few trades; signs flip |
| Long last hour / first half-hour every day | 23, 24 | −1.4, +0.3 | Nothing |

**Near misses (logged only; NOT rescued):**
- **Rule 4, opening drive:** the sign of 09:30-10:00, held to the close. +1.97 bp, positive in all 4 periods, beats placebo, p .10. On MNQ that is about $5.8 per trade on 1 micro, with a daily Sharpe of 0.017.
- **Rule 11, midday range breakout:** +1.16 bp, positive in all 4 periods, beats placebo, p .14.

Both are far too small for the income objective (the best daily Sharpe in the library is 0.05, against the 0.15+ target).

**For the owner's objective:** price-only intraday rules at 1-minute resolution, whether technical, statistical or probability-based, do not produce a steady daily income on MNQ in either era. The frequent rules (hundreds to 1,300 trades a year) are exactly the ones that lose to costs.
