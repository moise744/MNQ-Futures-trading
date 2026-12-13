# Phase 5 — Hypothesis OO Pre-Registration: Turn-of-Month Effect

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_oo_turn_of_month.py` is run.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

The turn-of-month effect (Ariel 1987; replicated internationally by McConnell & Xu 2008) is one of the
longest-standing documented calendar anomalies in equity index returns: systematic net-buying pressure from
pension fund and 401(k) contribution cycles, payroll-linked retirement deposits, and month-end portfolio
rebalancing concentrates around month boundaries, producing anomalously positive index returns during a short
window spanning the last trading day of the month and the first few trading days of the next. Named loser:
non-price-sensitive, calendar-scheduled institutional/retirement buy flow that must transact near month-end/
month-start regardless of price, creating temporary demand pressure that the rest of the month does not share.

This project's own prior Template D calendar-cadence work (`EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS_2026-08-07.md`)
tested weekend gaps, monthly OpEx (directional and volatility), post-FOMC drift, and the pre-holiday effect —
**turn-of-month itself was never tested**, confirmed by direct search of that roster and this project's report
archive before writing this pre-registration.

## 2. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 to 2023-12-31 (development block only).
- **Trading-day construction**: `build_fully_corrected_profile` reused directly from
  `scripts/phase8_hypothesis_s_full_correction_retest.py` — corrected trading-date sequence and its own
  full-session (Globex-inclusive) daily close, exactly as already validated for H_S.
- **TOM window definition (Ariel's own standard)**: for each month boundary, the window is the last trading day
  of month M plus the first 3 trading days of month M+1 — 4 trading days total, inclusive.
- **One bet per occurrence** (not per day, since the 4 days within one window are not independent): cumulative
  return = `close[window_end] − close[window_start − 1]`, i.e., the close immediately before the window began
  through the close of the window's last day. ~48 occurrences expected across the 4-year development block (one
  per month boundary, first/last boundary of the sample excluded if the window would run off either edge).

## 3. Statistical test

- `block_bootstrap_mean` on the per-occurrence cumulative returns, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 8.0 MNQ points — explicitly derived as 4 × the session's standard 2.0pt single-day
  floor, since this is a 4-trading-day cumulative measure, not an arbitrary new number.
- **Alpha**: 0.05, one-sided (positive mean = TOM effect present, matching the literature's documented direction).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND `mean > 8.0`. Otherwise NOT SUPPORTED.

## 4. Pre-registered descriptive comparison (not part of the primary decision rule)

- Mean per-occurrence return scaled to a random non-overlapping 4-trading-day window baseline (all other 4-day
  blocks in the sample), reported descriptively to give a sense of whether TOM windows look different from an
  "any 4 days" baseline — not a second formal hypothesis test.
- Year-by-year breakdown, descriptive, per standing practice this continuation.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

A calendar-cadence/institutional-flow mechanism has a natural timeframe of days (RESEARCH_RULES.md 0.16's "institutional
execution" and "session dynamics" rows both span this range) — a 4-trading-day window is squarely within that.
No new data source needed; reuses the already-validated corrected daily-close series.

## 6. Variant budget

Trial 69 of the 75-trial MNQ budget (10 remaining before this trial; 9 after). Will be logged via `log_trial()`
regardless of outcome.
