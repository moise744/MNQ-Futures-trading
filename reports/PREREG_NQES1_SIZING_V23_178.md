# PREREG v23.178: NQES1 sizing for a $200 account, two-era (tactics loop, tick 4)

**Written 2026-10-19 00:20 Kigali, before running.**

**Data:** NQES1 per-trade net (bp) and U (0.25 × the causal median spread range) from the v23.171 run (no stop, frozen rule): era A 594 trades, era B 442.

**Unit:** NQES1 has no stop, so the sizing unit is **D = 4U** (about one standard deviation of a trade's outcome). A trade at −1D loses fraction f of equity. Per-trade outcome in units: x = net / D.

**Schemes:**
- fixed $4 per D;
- fixed $10 per D;
- f = 1 / 2 / 3 / 4 / 5 / 6 / 8 / 10% of equity per D.

Start $200; 36 months; 10,000 month-block bootstrap paths.

**Selection (era A):** highest median with P(≤ $50) ≤ 5%.

**Validation (era B):** PASS if the chosen f's median ≥ fixed $10's and P(≤ $50) ≤ 5%. A realistic stress (net − 1 bp per trade) is reported.

**Also reported:** the worst single trade in units, and the Kelly fraction.

**Feasibility note** (engineering, reported): the notional per leg at f = 5% and $200 equity is $10 / D. It needs two index-CFD legs.

Engineering only. No rescue.
