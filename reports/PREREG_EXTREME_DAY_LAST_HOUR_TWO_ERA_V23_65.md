# Extreme intraday move -> last-hour reversal, two-era (pre-registered 2026-10-02, before computing)

**Event:** |open(09:30) → close(15:00)| in bp, scaled by the causal 20-day mean of the same quantity, is in the top decile vs the prior 250 sessions (causal).

**Outcome:** 15:00 → 15:59, in the direction opposite to the day's move (fade), net 0.942 bp (CFD) / 1.5 pt (MNQ). Two-sided, but fade is named as the prediction.

**Bar:** same sign in all 4 sub-periods, net > 0 in all 4, pooled p < .05. A continuation reading is reported too.


## RESULT (2026-10-02, `scripts/extreme_day_last_hour_two_era.py`)
- 338 extreme-move days (causal top decile), 2012-2025.
- **Fade (the named prediction): REJECTED.** -7.07 bp (p .007), negative in all 4 sub-periods.
- **Continuation (two-sided, declared before running): PASSES the bar.** +5.17 bp net (p .046), positive in ALL 4 sub-periods (+4.1 / +6.0 / +3.4 / +6.7). Baseline (all days) +0.29.
- **Robustness (descriptive):**
  - dose-response with extremity: q.70 +2.3, q.80 +2.2 (2020-22 negative), q.90 +5.7, q.95 +8.9 (all 4 sub-periods positive at q.90 and q.95);
  - **concentrated on DOWN days** (+8.9 bp vs up days -0.0);
  - median +0.4, win 50%: tail-driven;
  - 8/14 years positive (2018 +26.7, 2022 +21.9, 2025 +30.4; 2020 -20.4).
- **Mechanism (credible, published):** end-of-day hedging flows push in the direction of the day's move, strongest on large down days. Sources: leveraged/inverse ETF rebalancing (Cheng & Madhavan 2009) plus short-gamma dealer hedging into the close. The archived LETF report (MARGINAL, MNQ 2020-23) is the same family.
- **Classification:** PROMISING / UNRESOLVED (VALIDATION PENDING). The first price-only pattern to be consistent across both eras. Tail-driven and down-day-concentrated. **S2 (2026) would hold only about 10 events, so it is not spent. Needs S1 forward data.**
