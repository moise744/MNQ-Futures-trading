# PREREG v23.181: ODM1-T + NQES1 on one $200 account, two-era (tactics loop, tick 7)

**Written 2026-10-19 01:12 Kigali, before running.**

**Per-day units:**
- ODM1-T: net R (`odm1t_levers`).
- NQES1: net / D, with D = 4U (v23.171 / v23.178 rows).

Both use frozen rules and are merged by date. On days without a signal, that leg is 0. Both are decided at 09:35 NY.

**Schemes** (fraction of current equity per unit, daily compounding):
- **P0:** ODM1-T 5% alone;
- **P1:** ODM1-T 2.5% + NQES1 2.5%;
- **P2:** ODM1-T 4% + NQES1 2%;
- **P3:** ODM1-T 5% + NQES1 2.5%.

36 months, whole-month bootstrap, 10,000 paths.

**Selection (era A 2012-19):** the highest median with P(≤ $50) ≤ 5%.

**Validation (era B):** PASS if the pick beats P0's median **and** has P(≤ $50) ≤ P0's + 1pp. Realistic stress: ODM1-T −0.06R and NQES1 −1 bp per trade.

Engineering only. No rescue.
