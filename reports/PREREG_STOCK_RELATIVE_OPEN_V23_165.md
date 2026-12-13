# PREREG v23.165: stock-vs-Nasdaq opening relative momentum, XSO family (owner: "find other edges", chose "the best")

**Written 2026-10-18, before running any stock relative-open number.**

**Why:**
- The surviving edges sit at the cash open: ODM1 (index continuation) and NQES1 (Nasdaq-vs-S&P relative continuation).
- The cross-sectional analogue is untested: a large Nasdaq stock that strongly out- or under-performs the index in the first 5 minutes keeps doing so for the rest of the day.
- Mechanism hypothesis (unproven): stock-specific opening order imbalance (news, analyst notes, institutional orders) is worked through the day.
- Not a duplicate: v23.106 tested each stock's *outright* opening move (fail); this tests the move *relative to the index*.

**Data:**
- Dukascopy single-stock CFDs (broker quotes; layer A+G), 20 names, 2020-2025, and MNQ 1-minute bars as the index leg.
- **2026 Jan-May is sealed** for this family: 10 names have 2026 files, never loaded by any test. It is used once, later, only if the discovery passes.
- Session validity: the stock needs ≥ 50 distinct RTH closes (standing frozen-quote check, v23.122), and quotes within 3 minutes of 09:30 / 09:34 / 09:35 / 15:59 for both legs (nearest-bar rule).

**Signal:**
- rel = stock return 09:30 open → 09:34 close, minus MNQ's return over the same window (bp).
- Trade when |rel| > the causal top tercile of that stock's own prior 250 valid sessions (minimum 120).

**Trade:**
- In rel's direction, buy (or sell) the stock and take the opposite position in MNQ with equal notional, from the 09:35 open to the 15:59 close.
- Net = sign(rel) × (stock return − MNQ return) − cost.
- Base cost 3.0 bp per pair (stock about 2 bp spread + fees, MNQ leg about 1 bp). A 6 bp stress is reported.

**Unit of test:** the daily average net across all trades that day (equal weight). Several stocks on the same day are correlated, so a per-trade t-test would overstate significance.

**PASS (all required):**
1. pooled daily-mean net > 0, one-sided p < .05;
2. mean > 0 in both halves (2020-22 and 2023-25);
3. above the 95th percentile of a placebo that randomises each trade's sign (1,000 runs).

**Reported, not gated:**
- by year; per stock;
- the outright stock version (no index hedge);
- the 6 bp stress;
- correlation with ODM1-T and NQES1 daily P&L.

**If it passes:** freeze it as XSO1. Then run a one-shot check on 2026 (10 names) with the frozen rule (pass = net > 0). It needs S1 forward data either way.

**No rescue; no parameter search.**
