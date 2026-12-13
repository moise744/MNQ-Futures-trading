# PREREG v23.163: NQES1 with stop-loss and trailing management (owner: "keep hunting... with even stoploss")

**Written 2026-10-18, before running.**

**Entries:** frozen NQES1 (v23.112). The signal is R = Nasdaq-minus-S&P return 09:30 → 09:34. When |R| is in the causal top tercile (prior 250 sessions), trade the pair in R's direction from 09:35.

**Path:** each minute's spread return S(t), in bp from the 09:35 opens, signed by the trade direction. It uses both legs' 1-minute closes, forward-filled up to 3 minutes. The base exit is 15:59.

**Risk unit:** U = 0.25 × the median of the prior 20 sessions' spread-path range (max − min of S over 09:35-15:59, unsigned). It is computed on all sessions and is causal.

**Stop mechanics:**
- A stop triggers when a 1-minute close of S is at or through the stop level.
- The exit is at the **next minute's open of both legs** (realistic; no fill at the trigger level).
- Costs are as frozen: era A 1.942 bp; era B 1.5 MNQ pt in bp + 1.0 bp. One round trip per trade.

**Variants:**
- **V0:** no stop (baseline; must reproduce the frozen NQES1 era results).
- **V1:** fixed stop at −1U.
- **V2:** chandelier 1U (stop = best close − 1U, initial −1U).
- **V3:** chandelier 1.5U.
- **V4:** chandelier 2U.
- **V5:** stop −1U; after +1U, move to breakeven, then trail 1U.

**Selection** (pre-registered): among V1-V5, pick the one with the highest per-trade Sharpe on **era A** (CFD 2012-19, VALID50 sessions only, standing check v23.122).

**Validation on era B** (MNQ 2020-25 + S&P CFD), one shot. PASS needs both:
- the chosen variant's per-trade Sharpe on era B is higher than V0's;
- its era-B mean net is > 0 with one-sided p < .05.

Everything else is reported, not selected.

**Boundary:** V0 must match v23.122 (era A, about +3.27 bp) and v23.112 (era B, +2.79 bp) to within construction differences, which must be explained.

**No rescue.** Variants that are not selected stay descriptive. 2026 is not used.
