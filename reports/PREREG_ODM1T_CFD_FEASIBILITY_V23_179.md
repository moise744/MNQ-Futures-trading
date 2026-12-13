# PREREG v23.179: ODM1-T on a Nasdaq-100 CFD with $200: lot rounding and spread stress (tactics loop, tick 5)

**Written 2026-10-19 00:38 Kigali, before running.**

**Data:** the frozen ODM1-T trades in era B 2020-May 2026, per trade: R in points and the net result in R (`odm1t_calendar.json`).

**Sizing:** 5% of equity per R → $ per point = 0.05 × equity / R_pts, rounded **down** to the broker size step q. If the rounded size is 0, the trade is skipped.

**Grid:**
- q = $0.01 / $0.05 / $0.10 / $1.00 per point;
- extra CFD cost c = 0 / 1 / 2 / 4 index points per round trip (on top of the 1.5-pt cost already in the results).

**Report per cell:**
- actual-order final equity from $200;
- the skipped-trade share;
- the effective average risk %;
- the 36-month bootstrap median and P(≤ $50).

**Pass (feasible):** the q = $0.10, c = 2 cell keeps ≥ 80% of the q → 0, c = 0 bootstrap median, with P(≤ $50) ≤ 5%.

Engineering only.
