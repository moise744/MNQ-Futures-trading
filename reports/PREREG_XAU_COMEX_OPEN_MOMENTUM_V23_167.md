# PREREG v23.167: gold COMEX-open momentum (XGO family; owner approved gold 2026-10-18)

**Written 2026-10-18, before any gold opening-move outcome was computed.**

**Why:**
- MNQ's strongest two-era result is opening-auction continuation (ODM1, v23.101-v23.102). It failed in FX (FXF-16, FXF-18), on the S&P and on single stocks, so it is specific to the venue where the main auction happens.
- Gold's own primary US session opens at **08:20 New York** (the COMEX gold floor/day-session open; its settlement is 13:30 NY).
- Earlier gold work tested the **London** 07:00 first bar (MARGINAL fade) and the price relationship around the **NYSE** open (H39), but never the COMEX open.
- **Mechanism hypothesis (unproven):** US hedgers, dealers and funds put on their first large orders at the COMEX open, and that order imbalance is worked through the session.

**Data:** Dukascopy XAU/USD 1-minute bid + spread (broker quotes, labelled), 2008-2023, in 4 sub-periods: 2008-11 / 2012-15 / 2016-19 / 2020-23. **2024-2026 are not loaded** (held for a one-shot later).

**Signal:**
- M = XAU/USD mid-price return from the 08:20 NY bar open to the 08:24 bar close.
- Trade when |M| > the causal top tercile of the prior 250 valid sessions (minimum 120); the same definition as ODM1.
- Valid session: a weekday with the 08:20, 08:24, 08:25 and 13:29 bars present and at least 200 distinct closes between 08:20 and 13:29 (frozen-quote check).

**Trade:**
- Follow M's direction. Entry at the 08:25 open (long buys the ask = bid + spread; short sells the bid). Exit at the 13:29 close (opposite side).
- Extra slippage $0.10 per round trip on top of the measured spreads. No stop in the primary test.

**PASS (all required):**
1. pooled mean net > 0, one-sided p < .05;
2. mean net > 0 in all 4 sub-periods;
3. above the 95th percentile of a sign placebo (1,000 runs).

**Reported, not gated:**
- gross and net in $ per oz and bp;
- by year;
- the fade direction;
- days with and without a US 08:30 data release (the 08:30 news lands 10 minutes after the signal: a disclosed confound);
- an ODM1-T-style trail (1R = 0.25 × the 20-day median 08:20-13:29 range, initial stop 1R, trail on 1-minute closes) as a descriptive management view;
- **falsification:** the same rule on a non-auction window (11:00-11:04 → 11:05-13:29). Should be weaker.

**If it passes:** freeze it as XGO1, run a power check, then a one-shot on 2024-25 (2026 kept for forward or later use).

**No rescue; no window changes.**
