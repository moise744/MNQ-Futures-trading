# CAA1 × FINRA buying-pressure state (pre-registered 2026-10-02, before computing; inspected 2020-2025)

**Why (review #3 queue item 3).**
- CAA1 is continuation after heavy-volume absorption at the prior-day high/low.
- If the prior day's aggregate mega-cap FINRA short-volume ratio (buying pressure, v23.25) is high, long continuation has a tailwind and short continuation a headwind, and vice versa.
- **One test**, aligned vs misaligned.

**Definition.**
- z = AGG z of the FINRA file for the session before the CAA1 trade day (from `reports/finra_short_volume_sessions.csv`, whose row for session d+1 carries the z of FINRA day d).
- Aligned = (LONG and z > 0) or (SHORT and z ≤ 0).

**Test:** Welch one-sided, mean net (aligned) > mean net (misaligned), α .05, on the CAA1-filtered trade log (market, 459 trades).

**Screens:** halves (2020-22 / 2023-25) and years.

**Adoption bar** (CAA1 is frozen; this would only become a NEW candidate "CAA1-FSV"):
- p < .05;
- same sign in both halves;
- the aligned subset net-positive in every year.


## RESULT (2026-10-02, `scripts/caa1_x_fsv.py`): NULL
- 452 of 459 trades have an FSV state.
- Aligned +6.84 pt (n=235, win 58%) vs misaligned +5.30 (n=217): diff +1.54, one-sided p .36.
- Halves: +7.0 vs +5.2; +6.7 vs +5.4 (same direction, small).
- By direction (mixed): LONG aligned +1.84 vs misaligned +3.50; SHORT aligned +14.48 vs +7.49.
- Adoption bar not met. CAA1 unchanged; no CAA1-FSV candidate.
