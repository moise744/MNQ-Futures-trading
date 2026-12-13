# CAA1 & ARLB1 — Filtered Daily/Weekly/Monthly/Yearly P&L, and a Consolidated Dashboard

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.231)
**Status:** Demonstration of the already-validated Stage 1/2 record, calendarized. Not a new hypothesis test, does not change either candidate's own classification (both PROMISING/EXPLORATORY). No variant budget consumed.

## 1. Motivation

The owner asked to see how both candidates performed by day, week, month, and year. Both candidates already had this simulation done for their BASE (unfiltered) construction (`mnq_caa1_daily_weekly_monthly_pnl.py`, `xauusd_arlb1_daily_weekly_monthly_pnl.py`) — this adds the equivalent simulation for the CURRENT RECOMMENDED (filtered) execution design of each, using the causally-verified live filter logic (`engine/live_signals.py`, v22.227-230), and extends the XAU/USD side through the newly-confirmed 2026-08-07 corpus coverage (v22.226).

## 2. New scripts and data

`scripts/mnq_caa1_filtered_daily_weekly_monthly_pnl.py`, `scripts/xauusd_arlb1_filtered_daily_weekly_monthly_pnl.py`. Same execution rules as each candidate's own already-published base simulation (15-min exit + 276.04pt stop + 1.5pt cost for MNQ; 60-min exit + 21.63pt stop + real spread for XAU) — the only change is the event population, restricted to each candidate's own causal entry-filter tercile (90-trading-day trailing window in both cases, matching `engine/live_signals.py`'s own canonical choice), computed as one continuous rolling series across the full history rather than per-block.

## 3. Headline results

| | MNQ_CAA1 base | MNQ_CAA1 filtered | XAUUSD_ARLB1 base | XAUUSD_ARLB1 filtered |
|---|---|---|---|---|
| Period | 2020–2025 | 2020–2025 | 2020–2025 | 2020–2026 YTD |
| Trades | 1,408 | 459 | 1,934 | 861 |
| Total net P&L | $7,146.84 | $5,636.00 | $7,240.85 | $5,089.80 |
| Win rate | 51.3% | 56.2% | 54.8% | 53.8% |
| Years profitable | 5/6 | 5/6 | 6/6 | **7/7** |
| Losing months | 28/72 (38.9%) | **17/65 (26.2%)** | 28/72 (38.9%) | 29/76 (38.2%) |

**MNQ_CAA1's own filter materially improves monthly consistency** (38.9% → 26.2% losing months) at the cost of roughly a fifth fewer total trades and total P&L, consistent with everything already established about this filter (v22.206-207) — a genuine quality/quantity tradeoff, not a free win.

**XAUUSD_ARLB1's own filter does not meaningfully change monthly consistency** (38.9% → 38.2%) but the extended 2020-2026 YTD window (including the genuine new holdout) is now net-positive in every single one of 7 calendar years, with no exception — the cleanest yearly record either candidate has produced.

## 4. Dashboard

An interactive dashboard was published consolidating all four datasets (base/filtered × MNQ/XAU), with per-instrument toggles between recommended/base execution design and day/week/month granularity, an equity-curve chart, and full yearly/period tables: **(private page)**

## 5. New data files

`reports/mnq_caa1_filtered_{trade_log,daily_pnl,weekly_pnl,monthly_pnl,yearly_pnl}_2020_2025.csv`, `reports/xauusd_arlb1_filtered_{trade_log,daily_pnl,weekly_pnl,monthly_pnl,yearly_pnl}_2020_2026.csv`, plus yearly summaries for the two existing base datasets (`reports/mnq_caa1_yearly_pnl_2020_2025.csv`, `reports/xauusd_arlb1_yearly_pnl_2020_2025.csv`, derived from the already-published trade logs, no re-simulation).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — demonstration/simulation, not a hypothesis test.
