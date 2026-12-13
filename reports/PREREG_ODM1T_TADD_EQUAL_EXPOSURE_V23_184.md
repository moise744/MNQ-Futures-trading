# PREREG v23.184: T-ADD at equal average exposure (base 3.5%) vs ODM1-T at 5%, two-era (tactics loop, tick 10)

**Written 2026-10-19 02:03 Kigali, before running.**

**Origin:** v23.183 FAILED its ruin bar at 5% base, because the add raises exposure. This is a **new candidate**, not a rescue. The independent rule: set the base fraction so that the average exposure equals plain ODM1-T's.
- The add fires on about 42% of trades, so the average units ≈ 1.42.
- Base = 5% / 1.42 ≈ **3.5%**, fixed now from the era-A add rate (42%).
- No other fraction is tried.

**Comparison:** T-ADD at 3.5% per unit-1 R vs ODM1-T at 5%, using the same per-trade series as v23.183 and a 36-month bootstrap from $200 (10,000 paths).

**PASS:** in **both** eras, T-ADD's median > ODM1-T's **and** P(≤ $50) ≤ ODM1-T's + 1pp. Realistic stress (−0.06R per unit) is reported, with the same comparison.

Forward-only if passed.
