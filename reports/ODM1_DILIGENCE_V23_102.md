# ODM1, opening first-5-minute momentum: diligence (v23.102)

Pre-registration: `reports/PREREG_ODM1_DILIGENCE_V23_102.md`. Script: `scripts/odm1_diligence.py`. Trades: `reports/odm1_trades.csv`. Grid: `reports/odm1_robustness_grid.csv`.

**Rule (frozen):**
- If \|09:30 open → 09:34 close\| is in the causal top tercile of the prior 250 sessions, follow that direction.
- Enter at the 09:35 open; exit at the 15:59 close. Intraday only.

**Two-era result (CFD 2012-19 + MNQ 2020-25):** 1,106 trades, **+8.75 bp net**. By sub-period: +5.0 / +13.1 / +3.6 / +13.1, positive in all four.

| Check | Result | Verdict |
|---|---|---|
| D1 robustness (144 cells: window 3/5/10/15 × tercile/quartile/quintile × delay 0/1/5 × exit 10:30/12:00/14:00/15:59) | **75% of cells positive in both eras** (bar 70%); median cell +5.70 bp; ODM1 ranks 22/144; holding longer is better (exit 10:30 median +2.2 → 15:59 +7.9) | **PASS** |
| D2 random direction | +8.75 vs 95th percentile +4.37 | **PASS** |
| D2 mirror (fade) | −10.66 bp | **PASS** (loses as it should) |
| D2 later windows | 09:35-09:39 +3.2 (2020-22 negative); 09:40-09:44 +2.7 (sign flips) | **PASS:** the opening minutes are special |
| D3 gap confound | sign(first 5 min) +9.9 bp (p .003) controlling for the gap sign (+1.9, p .58); with the gap +10.7, against it +7.0 | Not a gap artifact |
| D4 path (MNQ points) | net +14.3 pt; MAE median −102 pt, p10 −292, p1 −528; stops all reduce it (+6.4 to +9.7) | Wide intraday swings; no stop |
| D5 costs (MNQ) | +14.3 / +12.8 / +11.3 pt at 1.5 / 3 / 4.5 pt | Cost-robust |
| D7 correlation | with CAA1 −0.006; with OER1 +0.078 | Independent |

**Money (MNQ 2020-25, 1 micro):**
- 444 trades (74 per year); **+$28.60 per trade; +$8.52 per trading day**; win rate 53%.
- Worst trade −$1,079; max drawdown −$3,815; 54% of months positive; worst month −$1,879.
- By year: 2020 +1,794, 2021 −1,099, 2022 +994, 2023 −132, 2024 +3,918, 2025 +7,224.

**Monte Carlo (10,000 years):**

| Case | Median per year | Per day | P(losing year) | Capital for p99 DD ≤ 20% |
|---|---|---|---|---|
| Backtest | $1,913 | $7.65 | 27% | about $34k |
| Half edge | $945 | $3.78 | 39% | about $38k |

**Status:** **PROMISING / UNRESOLVED** (VALIDATION PENDING; mechanism to investigate: opening-auction price discovery and institutional orders worked through the day). Level 1.
- S2 is treated as opened: the v22.503 first-5-minute family printed 2026 results. So confirmation needs **S1 forward data**.
- Discovery evidence is strong but in-sample; the realistic edge is lower.

**Caveats:** two negative years on MNQ (2021, 2023); 2024-25 carry most of the MNQ profit.

## Mechanism probes (v23.105; descriptive; the rule is unchanged)
- **Dose-response:** the top 20% of first-5-minute moves +13.3 bp (n 222) vs the rest +7.6 → bigger opening pushes continue more.
- **Symmetric, not drift:** long +7.4 (n 571), short +10.2 (n 535); both sides positive in both eras (A: long +6.7 / short +12.4; B: +8.7 / +7.4).
- **The "information arrival" prediction fails:** CPI/payrolls mornings −1.5 bp (n 107) vs other days +9.8 (n 999); monthly-OPEX Fridays −3.3 (n 34); quad witching −12.2 (n 20, small).
- So ODM1 is **ordinary-day opening order-flow momentum** (an opening imbalance that keeps being worked through the session), not a reaction to scheduled news. On news or settlement mornings the first 5 minutes are noisier and do not continue.
- VIX terciles similar (low +8.9, mid +7.1, high +10.3).
- Mondays: era A −0.6, era B +11.4 (mixed).
- A "skip CPI/NFP and OPEX mornings" filter would be post-hoc: it is a **new candidate (forward data only)**, not an ODM1 change.

## Replication on other instruments (v23.106; pre-registered `reports/PREREG_ODM1_REPLICATION_V23_106.md`; `scripts/odm1_replication.py`): FAIL
| Instrument (Dukascopy CFD, 2020-25) | Net bp | 2020-22 / 2023-25 | Beats random? |
|---|---|---|---|
| S&P 500 | +0.53 | −1.11 / +2.32 | No (95th pct +6.76) |
| AAPL | +3.49 | −4.21 / +10.67 | No |
| MSFT | −1.31 | +0.39 / −2.90 | No |
| NVDA | +6.42 | +24.0 / −11.7 | No |

- The fresh S&P 2026 Jan-May check: +7.08 bp (40 trades), but the primary replication had already failed.
- Daily P&L correlation between the S&P version and MNQ ODM1: **0.68**. They trade on the same days, yet the S&P version earns about nothing.
- **Reading:** the general "US cash-equity opening order flow continues" mechanism is **not supported**. ODM1 works on the **Nasdaq-100** (2012-19 CFD and 2020-25 MNQ) but not on the S&P 500 or single mega-caps in 2020-25.
- **Status:** PROMISING / UNRESOLVED with **MECHANISM UNRESOLVED** (anomaly rule: needs two independent forward confirmations or α ≤ .01), and an added **instrument-specificity caution**.

## Deep dive (v23.107; pre-registered `reports/PREREG_ODM1_DEEP_DIVE_V23_107.md`; `scripts/odm1_deep_dive.py`; rule frozen)
- **A1 profit timing:** about 2/3 of the day's P&L is earned by 11:00 (era A 63%, B 68%), and 72-85% by 12:00.
- **A2 entry delay:**
  - **era B tolerates manual entry** (09:35 +8.0 bp; 09:40 +5.4; 09:45 +7.4; 10:00 +4.8; 10:30 +3.9);
  - era A decays faster (+9.3 → +7.3 at 09:40 → +5.6 at 10:00).
  - Practical: enter by about 09:45 NY (15:45 Kigali).
- **A3 exits:**
  - no alternative is better in both eras;
  - 14:00 exit B +17.1 pt / A +9.1 bp (about equal to 15:59's A +9.3);
  - 2R target B +15.8 / A +5.8;
  - trailing and breakeven stops lower;
  - **15:59 kept.**
- **A4 opening volume (era B only):** first-5-minute volume vs its 20-day mean, terciles: low **+24.7 pt**, mid **+24.1**, **high −5.9** (n 148 each). The order-flow-persistence prediction (more volume → more continuation) is **reversed**. Heavy-volume (news-type) openings do not continue; big moves on normal volume do. This is consistent with the CPI/NFP and OPEX findings (v23.105).
- **A5 close location:** 97% of signals close strongly in the 5-minute range (uninformative).
- **A6 risk (1 micro):**
  - longest losing streak 5;
  - **longest time under water 148 trades (about 2 years)**;
  - worst 20-trade window −$2,215; max DD −$3,815.
- **A7 small account:** a Nasdaq-100 CFD at $0.10/pt gives +$1.43/trade, +$0.43/trading day, worst trade −$54, max DD −$191 → about $950 needed for DD ≤ 20% (CFD costs differ; check broker).
- **New idea for forward data only: ODM2** = ODM1 but skip days whose first-5-minute volume is in the top tercile vs its 20-day mean (and/or scheduled CPI/NFP/OPEX mornings). It is post-hoc, so ODM1 itself is unchanged.

## ODM2 era-A check, yearly record, DSR (v23.108; pre-registered `reports/PREREG_ODM2_ERA_A_CHECK_V23_108.md`; `scripts/odm2_era_a_check.py`)
- **ODM2 (skip high-opening-volume days) FAILS on the 2012-19 era,** with the CFD quote-volume proxy (correlation 0.55 with real volume).
  - High-activity opens did BETTER: +15.9 bp vs low+mid +5.7 (2012-15: +5.4 vs −1.7; 2016-19: +20.5 vs +9.5; diff p .31).
  - The era-B volume split is therefore **not supported** (likely noise, or a proxy limitation). ODM2 is not pursued; ODM1 unchanged.
- **ODM1 per year (net bp):**

  | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | +8.3 | +9.2 | +14.3 | −6.8 | +16.2 | +13.5 | +21.4 | −6.5 | +19.3 | −4.2 | +3.1 | −0.4 | +11.5 | +20.4 |

  **10 of 14 years positive.**
- **Statistical strength:**
  - per-trade Sharpe 0.0795 (n 1,106; skew 0.98; kurtosis 13.5);
  - PSR vs 0 = 0.997;
  - **DSR with 18 trials (map family) = 0.79; with 162 trials (map + grid) = 0.48**;
  - bootstrap 95% CI of the mean +2.3 to +15.3 bp.
- **Reading:** positive and fairly persistent, but after correcting for the search it is **not conclusive**. That is consistent with PROMISING / UNRESOLVED; only forward data can decide.
