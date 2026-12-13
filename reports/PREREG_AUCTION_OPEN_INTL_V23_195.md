# PRE-REGISTRATION v23.195: opening-auction continuation on European cash indices (DAX, FTSE)

Written 2026-10-22, before any DAX or FTSE minute data exists in this project. The download started the same day.

**Why.** ODM1's profit grows with the size of the Nasdaq-100 opening move in every sub-period (v23.194 dose-response). Its continuation is specific to the US cash-equity open:
- it does not appear at the Globex, Tokyo or London session opens on MNQ (v23.104);
- it does not appear on the S&P, single stocks or gold.

One explanation is the **opening auction imbalance** of the index's own cash market. If that is right, indices with their own cash opening auction should show the same effect at **their** open:
- the DAX (Xetra opening auction, cash trading from 09:00 Frankfurt);
- the FTSE 100 (LSE opening auction, continuous from 08:00 London).

A pass would be a new, independent strategy at a different time of day. A failure would mean ODM1 is Nasdaq-specific, which counts against the auction reading.

**Data.** Dukascopy free 1-minute BID CFD candles:
- DEUIDXEUR (DAX) and GBRIDXGBP (FTSE 100), 2012-2025;
- 2026 is not fetched (kept unseen for a later one-shot check).

These are broker quotes, labelled as such. The data is checked before use:
- spot-check a known level per index;
- check that the open is visible as a jump in activity;
- drop frozen-quote sessions (fewer than 50 distinct closes in the cash session; standing check v23.122).

**Rule (frozen now, copied from ODM1).**
- **Session time is local** (Europe/Berlin, Europe/London); the open is local, so DST is handled automatically.
  - DAX: open 09:00, signal M = 09:00 open → 09:04 close, entry at the 09:05 open, exit at the 17:29 close.
  - FTSE: open 08:00, signal 08:00 → 08:04, entry 08:05, exit at the 16:29 close.
- Trade when |M| > the causal 2/3 quantile of |M| over the prior 250 sessions (minimum 120). Direction = sign(M).
- **Two management versions, both reported:**
  - **H (hold)**: ODM1;
  - **T (trail)**: ODM1-T, with a 1R chandelier on 1-minute closes and R = 0.25 × the prior-20-session median cash-session range.
- **Cost:** 1.5 bp round trip (a conservative CFD spread plus slippage; Dukascopy BID-only data, no spread series). Also reported at 3 bp.

**Test (per index; family = 2 indices × 2 versions = 4; Holm).**
- Era A 2012-19 and era B 2020-25.
- **PASS for an index/version:**
  1. net mean > 0 in both eras;
  2. positive in at least 3 of the 4 sub-periods (2012-15, 2016-19, 2020-22, 2023-25);
  3. pooled one-sided p < .05 after Holm across the 4;
  4. above the random-direction placebo's 95th percentile (same days).

**Mechanism checks (reported, not gates).**
- Dose-response: LOW / MID / TOP tercile mean, gross.
- Fade direction.
- A placebo window one hour later (DAX 10:00, FTSE 09:00).

**Afterwards.** Any PASS is a new candidate (two-era discovery passed), to be confirmed once on 2026 data fetched afterwards, and then forward. A FAIL is logged NULL, with no rescue (no other windows, thresholds or exits).
