# MNQ_CAA1 — Daily, Weekly, and Monthly P&L Simulation (2020–2025)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.35)
**Status:** A concrete demonstration of the already-validated Stage 1/2 record, calendarized. **Not a new hypothesis test and does not change `MNQ_CAA1`'s own classification (PROMISING/EXPLORATORY).** No additional variant budget consumed.
**Script:** `scripts/mnq_caa1_daily_weekly_monthly_pnl.py`
**Raw data**: `reports/mnq_caa1_trade_log_2020_2025.csv` (every trade), `reports/mnq_caa1_daily_pnl_2020_2025.csv`, `reports/mnq_caa1_weekly_pnl_2020_2025.csv`, `reports/mnq_caa1_monthly_pnl_2020_2025.csv`

## 0. Is this "a strategy"? (asked directly, answered directly)

**Not yet, formally.** Per this project's own classification standard (RESEARCH_RULES.md §23), `MNQ_CAA1` is **PROMISING/EXPLORATORY**, not **SUPPORTED**. It has real, extensively-tested evidence behind it (two-gate development/validation pass, 6-of-6-year replication, a 12-cell parameter-robustness pass, a formally pre-registered trial with PSR and CPCV computed, and working Stage 2 execution rules — an exit method and a stop that were tested head-to-head, not assumed) — genuinely the strongest candidate this entire program has produced. But it is still missing, by this project's own explicit bar: DSR (not yet computable — needs more formal trials over time), individually-significant net-of-cost results in *each* block (only the pooled sample clears significance), an independently broker-verified cost figure, a live-data parity check, and any forward paper-trading history. **What follows is a simulation of what the already-tested rules would have produced historically — a demonstration for intuition, not new proof the edge exists.**

## 1. What was simulated

The exact execution rules adopted in Stage 2 (v22.33), applied to every `MNQ_CAA1` signal in the full available history:

- **Entry**: continuation in the direction of a heavy-volume (top-tercile) test of the prior RTH day's own high/low that does not break the level.
- **Exit**: 15-minute time exit, *unless* the running adverse excursion reaches 276.04 points ($552.08/contract) first — the catastrophic-only stop derived from the development block's own MAE distribution (3× its 95th percentile), frozen and applied unchanged.
- **Cost**: the disclosed 1.5-point ($3.00) round-turn assumption used throughout this candidate's record — not yet broker-verified (per the cost-sensitivity sweep, v22.35, the true breakeven is ≈3.98 points, so real costs would need to be materially higher than assumed before this picture changes qualitatively).
- **Size**: 1 MNQ Micro E-mini contract ($2/point). The recommended sizing convention (1% of equity against the now-capped $552 max) implies an account of ≈$55,200 for this 1 contract — scale the dollar figures below linearly for a different account size or contract count.
- **Period**: the full combined development (2020–2022) and validation (2023–2025) sample, exactly as already validated — this is a concatenation of the two already-tested blocks, not a new construction or a fresh out-of-sample claim.

## 2. Headline numbers

- **1,408 total trades** over 2020–2025 (773 long, 635 short)
- **Only 2 trades (0.14%) hit the catastrophic stop** — it is doing its job as a rare backstop, not an active part of day-to-day behavior
- **Total net P&L: $7,146.84** (1 contract, 6 years)
- **Mean net P&L per trade: $5.08** — consistent with the ≈2.5-point net edge already established
- **Win rate: 51.3%**
- **Selectivity**: signals occur on 76.6% of RTH trading days (1,185 of 1,548), averaging 1.19 trades per active day — this is a fairly frequent, not a rare, signal

## 3. Yearly summary

| Year | Trades | Net P&L | Win rate | Cumulative |
|---|---|---|---|---|
| 2020 | 228 | +$1,432.00 | 51.3% | $1,432.00 |
| 2021 | 235 | −$3.50 | 50.6% | $1,428.50 |
| 2022 | 249 | +$2,113.00 | 53.4% | $3,541.50 |
| 2023 | 246 | +$128.00 | 49.2% | $3,669.50 |
| 2024 | 218 | +$1,353.50 | 52.8% | $5,023.00 |
| 2025 | 232 | +$2,123.84 | 50.9% | $7,146.84 |

Five of six years net-positive; 2021 is essentially flat (−$3.50 on 235 trades) rather than a genuine losing year. This is consistent with, and a slightly different cut of, the already-reported 6-of-6-year gross replication (v22.8) — here shown net of costs and the stop, in dollars.

## 4. Monthly breakdown (all 72 months)

| Month | Trades | Net P&L | Win rate | Cumulative | Drawdown |
|---|---|---|---|---|---|
| 2020-01 | 25 | −$201.50 | 44.0% | −$201.50 | $0.00 |
| 2020-02 | 15 | −$337.50 | 40.0% | −$539.00 | −$337.50 |
| 2020-03 | 16 | −$405.00 | 43.8% | −$944.00 | −$742.50 |
| 2020-04 | 17 | +$676.50 | 52.9% | −$267.50 | −$66.00 |
| 2020-05 | 19 | +$323.50 | 63.2% | $56.00 | $0.00 |
| 2020-06 | 22 | +$77.00 | 50.0% | $133.00 | $0.00 |
| 2020-07 | 22 | −$211.00 | 40.9% | −$78.00 | −$211.00 |
| 2020-08 | 19 | +$64.00 | 57.9% | −$14.00 | −$147.00 |
| 2020-09 | 20 | +$341.00 | 50.0% | $327.00 | $0.00 |
| 2020-10 | 17 | +$307.50 | 58.8% | $634.50 | $0.00 |
| 2020-11 | 18 | +$736.00 | 55.6% | $1,370.50 | $0.00 |
| 2020-12 | 18 | +$61.50 | 61.1% | $1,432.00 | $0.00 |
| 2021-01 | 17 | +$501.50 | 58.8% | $1,933.50 | $0.00 |
| 2021-02 | 18 | −$284.00 | 38.9% | $1,649.50 | −$284.00 |
| 2021-03 | 19 | −$114.50 | 52.6% | $1,535.00 | −$398.50 |
| 2021-04 | 22 | −$376.50 | 27.3% | $1,158.50 | −$775.00 |
| 2021-05 | 16 | +$251.50 | 62.5% | $1,410.00 | −$523.50 |
| 2021-06 | 19 | +$8.00 | 63.2% | $1,418.00 | −$515.50 |
| 2021-07 | 16 | −$139.50 | 37.5% | $1,278.50 | −$655.00 |
| 2021-08 | 23 | +$494.50 | 69.6% | $1,773.00 | −$160.50 |
| 2021-09 | 22 | −$66.00 | 45.5% | $1,707.00 | −$226.50 |
| 2021-10 | 20 | −$245.50 | 50.0% | $1,461.50 | −$472.00 |
| 2021-11 | 20 | +$236.00 | 55.0% | $1,697.50 | −$236.00 |
| 2021-12 | 23 | −$269.00 | 47.8% | $1,428.50 | −$505.00 |
| 2022-01 | 23 | +$1,213.50 | 69.6% | $2,642.00 | $0.00 |
| 2022-02 | 20 | −$706.00 | 35.0% | $1,936.00 | −$706.00 |
| 2022-03 | 25 | +$948.50 | 60.0% | $2,884.50 | $0.00 |
| 2022-04 | 22 | −$227.50 | 59.1% | $2,657.00 | −$227.50 |
| 2022-05 | 21 | −$166.50 | 47.6% | $2,490.50 | −$394.00 |
| 2022-06 | 19 | +$501.00 | 63.2% | $2,991.50 | $0.00 |
| 2022-07 | 19 | −$586.00 | 42.1% | $2,405.50 | −$586.00 |
| 2022-08 | 21 | +$465.50 | 61.9% | $2,871.00 | −$120.50 |
| 2022-09 | 21 | +$209.00 | 42.9% | $3,080.00 | $0.00 |
| 2022-10 | 20 | +$83.00 | 50.0% | $3,163.00 | $0.00 |
| 2022-11 | 19 | −$1,017.00 | 42.1% | $2,146.00 | −$1,017.00 |
| 2022-12 | 19 | +$1,395.50 | 63.2% | $3,541.50 | $0.00 |
| 2023-01 | 20 | −$402.50 | 45.0% | $3,139.00 | −$402.50 |
| 2023-02 | 16 | +$139.50 | 56.2% | $3,278.50 | −$263.00 |
| 2023-03 | 21 | +$92.00 | 61.9% | $3,370.50 | −$171.00 |
| 2023-04 | 19 | −$233.00 | 42.1% | $3,137.50 | −$404.00 |
| 2023-05 | 22 | −$105.00 | 31.8% | $3,032.50 | −$509.00 |
| 2023-06 | 25 | −$448.00 | 40.0% | $2,584.50 | −$957.00 |
| 2023-07 | 18 | −$118.50 | 44.4% | $2,466.00 | −$1,075.50 |
| 2023-08 | 26 | +$145.50 | 53.8% | $2,611.50 | −$930.00 |
| 2023-09 | 21 | +$175.50 | 57.1% | $2,787.00 | −$754.50 |
| 2023-10 | 23 | +$260.50 | 52.2% | $3,047.50 | −$494.00 |
| 2023-11 | 15 | +$20.00 | 40.0% | $3,067.50 | −$474.00 |
| 2023-12 | 20 | +$602.00 | 65.0% | $3,669.50 | $0.00 |
| 2024-01 | 19 | +$98.00 | 63.2% | $3,767.50 | $0.00 |
| 2024-02 | 15 | +$40.00 | 46.7% | $3,807.50 | $0.00 |
| 2024-03 | 13 | +$202.50 | 53.8% | $4,010.00 | $0.00 |
| 2024-04 | 23 | +$234.00 | 47.8% | $4,244.00 | $0.00 |
| 2024-05 | 18 | −$30.50 | 55.6% | $4,213.50 | −$30.50 |
| 2024-06 | 19 | +$59.00 | 52.6% | $4,272.50 | $0.00 |
| 2024-07 | 18 | +$720.00 | 72.2% | $4,992.50 | $0.00 |
| 2024-08 | 20 | +$128.50 | 55.0% | $5,121.00 | $0.00 |
| 2024-09 | 21 | +$467.00 | 61.9% | $5,588.00 | $0.00 |
| 2024-10 | 20 | +$7.00 | 55.0% | $5,595.00 | $0.00 |
| 2024-11 | 18 | −$635.50 | 22.2% | $4,959.50 | −$635.50 |
| 2024-12 | 14 | +$63.50 | 42.9% | $5,023.00 | −$572.00 |
| 2025-01 | 16 | −$214.00 | 50.0% | $4,809.00 | −$786.00 |
| 2025-02 | 19 | +$209.00 | 57.9% | $5,018.00 | −$577.00 |
| 2025-03 | 20 | +$836.00 | 60.0% | $5,854.00 | $0.00 |
| 2025-04 | 16 | +$691.84 | 62.5% | $6,545.84 | $0.00 |
| 2025-05 | 20 | −$272.00 | 40.0% | $6,273.84 | −$272.00 |
| 2025-06 | 19 | −$507.00 | 36.8% | $5,766.84 | −$779.00 |
| 2025-07 | 25 | +$521.00 | 56.0% | $6,287.84 | −$258.00 |
| 2025-08 | 18 | +$205.50 | 55.6% | $6,493.34 | −$52.50 |
| 2025-09 | 17 | −$63.00 | 64.7% | $6,430.34 | −$115.50 |
| 2025-10 | 23 | −$124.00 | 43.5% | $6,306.34 | −$239.50 |
| 2025-11 | 15 | +$302.50 | 46.7% | $6,608.84 | $0.00 |
| 2025-12 | 24 | +$538.00 | 41.7% | $7,146.84 | $0.00 |

44 of 72 months (61.1%) net-positive; 28 (38.9%) net-negative. Best month: December 2022 (+$1,395.50, 19 trades). Worst month: November 2022 (−$1,017.00, 19 trades) — note both the best and worst month occurred in the *same* year (2022), which itself finished solidly positive (+$2,113.00).

## 5. Weekly and daily summary (full detail in the CSVs — 313 weeks / 1,185 active days, too many to embed here)

| Granularity | Active periods | Mean P&L | Median P&L | Std dev | Win rate | Best | Worst | Max drawdown* |
|---|---|---|---|---|---|---|---|---|
| Daily | 1,185 | $6.03 | $5.00 | $113.51 | 52.6% | +$909.50 (2025-04-09) | −$1,110.16 (2025-04-07) | −$1,466.00 |
| Weekly | 313 | $22.83 | $5.50 | $210.26 | 50.5% | +$1,138.00 (2022-W04) | −$686.00 (2022-W44) | −$1,328.00 |
| Monthly | 72 | $99.26 | $70.50 | $433.13 | 61.1% | +$1,395.50 (2022-12) | −$1,017.00 (2022-11) | −$1,075.50 |

*Max drawdown here is peak-to-trough on the cumulative curve **at that period's own granularity** (e.g. the daily figure looks at day-by-day cumulative P&L, not intraday/intraweek swings within a period) — the three figures are not directly comparable measures of the same underlying risk, they characterize drawdown as *observed at each level of aggregation*.

## 6. Honest interpretation

**This is a modest, grind-it-out edge, not a large one — exactly as this program's own §4/§6 always said to expect from a genuine small-stop scalp candidate**, not a flaw specific to this simulation. $5.08 net per trade, roughly a coin-flip-plus-a-little win rate (51.3%), and a monthly standard deviation ($433) several times the monthly mean ($99) — this is a low-Sharpe, high-trade-count effect that needs volume and time to compound into a meaningful total, not something that looks dramatic on any single day or week. The two clearest illustrations: 2021 was a full year at effectively breakeven, and November 2022 (−$1,017) and April 7, 2025 (−$1,110) were each large enough single periods to look alarming in isolation, while December 2022 (+$1,395.50) and April 9, 2025 (+$909.50) show the same-sized swings in the other direction just two trading days apart in the April 2025 case.

**The catastrophic stop is doing exactly what it was designed to do and nothing more** — 2 trades out of 1,408 (0.14%) — it is not shaping day-to-day results, only capping the tail.

**This is a simulation of the already-known record, not new evidence.** It does not resolve any of the open items in the Stage 3 deployment-readiness document (DSR, per-block net-of-cost significance, broker-verified costs, live-data parity, paper-trading) — it makes the *existing*, already-validated numbers concrete and calendarized so they can be examined directly rather than only as summary statistics.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — a demonstration/simulation, not a hypothesis test.
