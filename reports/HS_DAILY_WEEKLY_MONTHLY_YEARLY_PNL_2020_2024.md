# H_S (Value-Area Breakdown Reversion) — Full Daily/Weekly/Monthly/Yearly P&L, 2020–2024

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.416).
**Status:** Owner-directed demonstration/reporting work on an already-live strategy, mirroring
`MNQ_CAA1`'s own precedent (v22.36) — not a new hypothesis test, not logged against any variant
budget. H_S's own registered signal/stop construction is entirely unmodified.

## 1. Motivation

The owner asked for the same granularity of daily/weekly/monthly statistics for H_S that
`MNQ_CAA1` and Monday-RTH already have, plus an honest assessment of whether the candidate can
be improved. Prior to this report, H_S's own finest-grained published record was a 48-month
table (dev block only, 2020-2023) — no weekly table and no daily (mark-to-market) equity curve
existed anywhere in the project's own record.

## 2. Method

`scripts/hs_daily_weekly_stats_for_website.py` rebuilds the exact live signal (session closes
below the prior session's Value Area Low, `engine`-reused Value Area construction from
`scripts/hs_regenerate_monthly_performance.py`) and the exact live stop (2×ATR(14), `close - 2.0
* wilder_atr(14)`), replayed day-by-day under the "documented" fill convention (exact fill at
the computed stop level; else close on trading day 5) — the identical convention RESEARCH_RULES.md's own
published H_S dev/2024-OOS figures use (`scripts/hs_replay_validation.py`'s own "documented"
column). Sample: 2020-01-01 through 2024-12-31, the same window as the project's own already-
published two-gate split (dev 2020-2023, OOS 2024).

A genuine mark-to-market daily equity curve was built in addition (not previously computed
anywhere in this project for H_S): each trading day, every currently-open position is re-priced
at that day's own close, correctly summing concurrently-open positions where they overlap.

## 3. Result

**Sanity check against the already-published record**: 176 total trades reproduced exactly
matches the project's own published dev (n=141) + 2024 OOS (n=35) trial count — 141+35=176 —
confirming this is a faithful re-derivation of the same signal, not a different construction.

**Overall, 2020-2024**: 176 trades, 58.5% win rate, mean +$123.28/trade, total net +$21,696.45,
10.8% stopped out (19/176), mean hold 4.73 trading days. Best trade +$1,742.50; worst trade
−$1,881.50.

**Yearly** (by exit year): 2020 +$11,074.31 (n=32), 2021 +$6,615.86 (n=33), 2022 −$11,477.03
(n=39, the strategy's own only losing year), 2023 +$10,458.49 (n=36), 2024 +$5,024.83 (n=36,
genuinely out-of-sample).

**Monthly** (60 months, all active): 40 profitable (66.7%), 20 losing (33.3%). Best month
+$3,639.00 (Jul 2020); worst month −$3,773.90 (Jan 2022). 4 of the 5 worst months are inside
2022 (Jan −$3,774, Apr −$3,043, May −$2,390, Dec −$1,679).

**Weekly** (173 active weeks, grouped by trade exit week): 103 profitable (59.5%), 70 losing
(40.5%), 0 flat. Best week +$1,742.50 (week of 2022-11-14); worst week −$2,283.13 (week of
2024-04-15). Mean weekly +$125.41, median +$201.00.

**Daily, mark-to-market** (832 days with an open or closing position): 469 up days (56.4%), 363
down days (43.6%). Best day +$1,729.50 (2020-03-13); worst day −$1,789.00 (2024-08-01). Max
mark-to-market drawdown −$13,107.53.

**Streaks** (trade-level, chronological by exit date): longest winning streak 11 trades;
longest losing streak 8 trades.

## 4. "Can this be made better?" — consolidated from prior Phase 8 engineering work

Every prior attempt to improve on the live construction is already in the project's own record
(`reports/HYPOTHESIS_S_CONSOLIDATED_STATUS.md`); none has produced a validated improvement:

- **Delayed-confirmation entry** (wait for next-session confirmation before entering):
  `PHASE8_HYPOTHESIS_S_DELAYED_CONFIRMATION_ENTRY.md` — worse (+199.39→+71.92pt on the matched
  subset, p rises to 0.0508). The edge is front-loaded in the first post-signal session.
- **Early VAL-recovery exit** (exit as soon as price recovers to the reference level instead of
  the fixed 5-day hold): `PHASE8_HYPOTHESIS_S_EARLY_VAL_RECOVERY_EXIT.md` — also worse (+84.96→
  +53.14pt, p=0.0376). The reversion typically overshoots the reference level.
- **Hybrid (structural + ATR-floor) stop**: `PHASE8_HYPOTHESIS_S_HYBRID_STOP_COMPARISON.md` —
  SR/bet 0.1242, barely above the dead naive stop's 0.1225, despite needing ~$22.8K capital.
- **Penetration-scaled stop** (stop distance scales with breakout depth):
  `PHASE8_HYPOTHESIS_S_PENETRATION_SCALED_STOP.md` — a real, modest improvement over naive
  (SR/bet 0.1260→0.1525, ~$21K capital) but still well short of the live pure-ATR stop (0.2146,
  ~$45K).
- **The one still-open, genuinely promising lever**: `PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md`
  found 2022's own weak year traces specifically to a low-realized-volatility regime — the
  reversion effect is decisively concentrated in low-vol regimes (+154.60pt, p=0.0000) and
  absent in high-vol regimes (−20.48pt, p=0.696); H1 2022 independently confirmed as an
  89.9th-percentile-volatility outlier. This was explicitly disclosed as a **descriptive finding
  only** — never turned into a validated, tradeable volatility filter (budget was exhausted at
  the time it was found). It remains the clearest concrete path to reducing H_S's own
  2022-shaped losing months, not yet built or tested end-to-end.

## 5. Interpretation

This report changes no classification — H_S remains the project's own live, deployed strategy,
unmodified. It closes the specific gap the owner flagged (no daily/weekly resolution existed)
and consolidates, in one place, every already-tried improvement attempt so the honest answer to
"can we make it better" is traceable to its own evidence rather than restated from memory.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — demonstration/
reporting work on an already-live strategy, not a hypothesis test.
