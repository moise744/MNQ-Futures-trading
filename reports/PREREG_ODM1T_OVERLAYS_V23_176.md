# PREREG v23.176: drawdown de-risking and profit banking on top of 5% sizing, ODM1-T, two-era (overnight tactics loop, tick 2)

**Written 2026-10-18 23:46 Kigali, before running.** Same per-trade R series and bootstrap as v23.175. Start $200; 3 years.

**Overlays on 5% of equity:**
- **S0** plain 5%.
- **S1 drawdown de-risk:** risk 2.5% while equity is below 85% of its peak; otherwise 5%.
- **S2 profit banking:** whenever trading equity reaches 1.5× the last banking base, move half of the gain since that base to a safe pot (not traded). Then reset the base to the new trading equity. Wealth = pot + trading equity.
- **S3 = S1 + S2.**

**Criterion (fixed now):**
- An overlay "helps" if, versus S0, it raises the 10%-worst ending by ≥ 10%, while lowering the median by ≤ 10% and not raising P(≤ $50).
- Select on era A; validate on era B (backtest edge). The realistic edge (−0.06R) is reported as a stress.

**Reported:** median, 10% worst / best, P(end < $200), P(≤ $50), and the banked share.

Engineering only. No rescue.
