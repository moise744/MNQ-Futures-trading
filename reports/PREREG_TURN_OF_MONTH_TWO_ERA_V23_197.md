# PRE-REGISTRATION v23.197: turn-of-the-month effect on the Nasdaq-100 RTH session, two-era

Written 2026-10-23, before any result.

**Hypothesis** (Ariel 1987; Lakonishok & Smidt 1988; payroll and pension inflows at month turns): RTH returns are higher on turn-of-month (TOM) days than on other days.
- **Staleness gate:** this is a famous, published pattern, so it is presumed priced until shown otherwise.
- **Prior screens:** v23.23 (month-end rebalancing state) and v23.144 (ODM1-T on month-turn days) did not test the outright TOM long.

**TOM days:** the last trading session of each month plus the first 3 sessions of the next month, defined from the session calendar.

**Trade:** long the RTH session, 09:30 open → 15:59 close, on TOM days only.

**Data and costs:**
- Era A: USATECH CFD 2012-19 (frozen-quote sessions dropped, v23.122), cost 0.942 bp.
- Era B: MNQ 2020-25, cost 1.5 pt.

**Pass (all four must hold):**
1. TOM-day net mean > 0 in both eras.
2. TOM minus other-day gross mean > 0 in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25).
3. Pooled one-sided Welch p (TOM vs other days, gross) < .05.
4. TOM net mean > the 95th percentile of 2,000 random same-size day sets (long-only placebo).

**Also reported (descriptive):** each TOM day position (−1, +1, +2, +3) separately; trades per year; money per micro.

**If it fails:** NULL, with no rescue (no other window lengths).
