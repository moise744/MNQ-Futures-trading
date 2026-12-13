# PREREG v23.108: ODM2 (skip high-volume opens) checked on the independent 2012-19 era, plus ODM1 year-by-year and DSR

**Written 2026-10-11, before running.**

## Why this is a genuine check
- The ODM2 idea came **only** from MNQ 2020-25 (v23.107 A4): low/mid opening-volume terciles +24 pt, high −5.9.
- The 2012-19 Nasdaq CFD (era A) was never used to look at volume for ODM.
- The CFD has no exchange volume, only Dukascopy **tick/quote volume** (correlation with real MNQ volume 0.55 per minute in 2020, v23.36). It is a noisy proxy, labelled as such.

## Test (one shot on era A)
- **Opening activity:** CFD volume field over 09:30-09:34 ÷ its prior 20-session mean.
- Terciles are computed **within era A, causally** (cut-offs from the prior 250 sessions of ODM1 signal days).
- **ODM2 prediction:**
  - the net of ODM1 trades in the HIGH-activity tercile < the net in the low+mid terciles;
  - the low+mid group is net > 0 in both 2012-15 and 2016-19.
- **Pass:** both of the above, and the high-minus-rest difference is negative in both sub-periods.

## Also (descriptive, no new decisions)
1. **ODM1 per year** for all 14 years (2012-2025), with win rate.
2. **Statistical strength:**
   - probabilistic Sharpe (PSR) and Deflated Sharpe (DSR) of ODM1 per-trade returns;
   - number of trials = 18 (the v23.101 map family) and, conservatively, 18 + 144 (map + robustness grid);
   - bootstrap 95% CI of mean net bp.

**No rescue:** if ODM2 fails on era A, it stays an unconfirmed idea and is not tuned.
