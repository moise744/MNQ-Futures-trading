# PREREG v23.186: T-ADD threshold robustness (tactics loop, tick 12)

**Written 2026-10-19 02:36 Kigali, before running.** Threshold-artifact check (§4.12) on ODM1-T-ADD.

**Variants:** add trigger k ∈ {0.75, 1.0, 1.5} R.
- At the add moment, the stop is best − 1R = entry + (k − 1)R. So for k = 0.75, unit 1 is not fully at breakeven. Disclosed; it is part of the neighbourhood.
- Each variant uses its own equal-exposure base fraction = 5% / (1 + era-A add rate).

**ROBUST** if every variant beats ODM1-T at 5% on the 36-month median from $200 **and** has ruin ≤ ODM1-T's + 1pp, in both eras (backtest edge). Realistic stress reported.

Descriptive diligence. No rescue.
