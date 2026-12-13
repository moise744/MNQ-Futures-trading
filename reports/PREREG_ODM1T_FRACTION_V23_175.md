# PREREG v23.175: ODM1-T risk fraction for a $200 account, two-era (overnight tactics loop, tick 1)

**Written 2026-10-18 23:30 Kigali, before running.** The ODM1-T rule is frozen; only sizing is studied.

**Per-trade results in R** (net / R, where R = 0.25 × ADR20 at entry): era A (2012-19 CFD) and era B (2020-25 MNQ) from `odm1t_levers.entries/sim/net_bp`.

**Schemes:**
- fixed $4;
- fixed $10;
- fixed-fraction 1 / 2 / 3 / 4 / 5 / 6 / 8 / 10% of current equity, recomputed per trade.

Start $200; 3 years ≈ 246 trades; 10,000 block-bootstrap paths (whole months).

**Selection (era A):** the scheme with the highest median 3-year ending **subject to** P(equity ≤ $50 at any time) ≤ 5%.

**Validation (era B, one look):** PASS if the chosen scheme (i) has a median ending ≥ fixed $10's **and** (ii) has P(≤ $50) ≤ 5%. Both are checked at the backtest edge, and at the realistic edge (−0.06R per trade) as a stress.

**Also reported:** the analytic Kelly fraction per era, f* = argmax E[log(1 + f·R)].

Engineering only; no entry change. No rescue.
