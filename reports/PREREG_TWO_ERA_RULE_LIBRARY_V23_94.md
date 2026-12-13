# PREREG v23.94: Two-era intraday rule library (owner objective: daily income, any method)

**Written 2026-10-11, before running.** The owner unpaused MNQ and asked for a strategy that could produce steady daily income, using any method (technical, mathematical, probability, quantitative).

**Design:** one harness, 24 classic intraday rules with **standard textbook parameters fixed now** (no tuning), price-only (the 2012-19 CFD has no exchange volume).

**Data:**
- **Era A:** Dukascopy USATECH CFD RTH 2012-2019.
- **Era B:** MNQ RTH 2020-2025 (`reports/_intraday_cache/rth_days.pkl`).

S2 (2026) is not touched. Sessions need at least 380 RTH bars. Times are New York.

**Costs per round trip:**
- Era A: 0.942 bp;
- Era B: 1.5 MNQ points (expressed in bp of the entry price).

**Execution:** enter at the **next bar's open** after the signal bar closes (1-minute delay built in); exit at the stated bar's close; one position at a time per rule. Returns are in bp, net.

## Rules
**Breakout and momentum (hold to 15:59 unless stated)**
1. ORB15 breakout: first 1-min close beyond the 09:30-09:44 high/low (from 09:45 to 15:00), trade in the break direction.
2. ORB30 breakout: the same with the 09:30-09:59 range.
3. ORB15 failed break: after a break (rule 1), a close back inside the range within 15 bars → trade the opposite way.
4. Opening drive: sign of 09:30 → 09:59; enter 10:00.
5. Morning → afternoon: sign of 09:30 → 11:59; enter 12:00.
6. Last hour: sign of 09:30 → 14:59; enter 15:00.
7. Prior-day level break: first close above the prior RTH high (long) or below the prior low (short), 09:35-15:00.
8. Prior-day level failed break: break (rule 7) then a close back inside within 15 bars → opposite trade.
9. Gap and go: \|gap\| > 0.30% (open vs prior RTH close); trade in the gap direction from 09:31.
10. Gap fill: same gaps, trade toward the prior close from 09:31; exit at the prior close (limit, filled only if traded through by 1 tick-equivalent of 0.5 bp) or 15:59.
11. Midday range breakout: first close beyond the 11:30-13:29 range, 13:30-15:00.
12. Inside-day ORB30: rule 2, only on days after an inside day (prior high < high two days ago and prior low > low two days ago).
13. NR7 ORB30: rule 2, only on days after the narrowest RTH range of the last 7 days.
14. Trend day: first-hour range > 1.5x its 20-day average and the 10:29 close in the top/bottom 20% of the first-hour range → trade that way from 10:30.

**Mean reversion and probability (intraday; exit after a fixed hold; no overlap)**
15. RSI(2) on 5-min closes < 5 → long; > 95 → short; exit after 30 minutes. (10:00-15:15 signals.)
16. Bollinger(20, 2) on 5-min closes: close outside the band → fade; exit after 30 minutes.
17. VWAP stretch: price-weighted VWAP proxy (mean of typical price since 09:30); \|close − VWAP\| > 2× the session's running SD of (close − VWAP) after 10:00 → fade toward VWAP; exit after 30 minutes.
18. 5-minute shock fade: a 5-min return beyond 3× the trailing 60-bar SD of 5-min returns → fade; exit after 15 minutes.
19. 5-minute shock follow: the same shock → follow; exit after 15 minutes.
20. Four same-direction 5-min bars in a row → fade; exit after 15 minutes.
21. Open-drop reclaim: price falls ≥ 0.75% below the open, then a close back above the open before 14:00 → long to 15:59.
22. Open-pop fade: mirror of 21 (rise ≥ 0.75%, then back below the open → short).

**Calendar and time-of-day (always in the market for the window; long only)**
23. Long 15:00 → 15:59 every day.
24. Long 09:30 → 09:59 every day.

## Pass rule (per rule)
1. Net mean per trade > 0 in **all four sub-periods** (2012-15, 2016-19, 2020-22, 2023-25).
2. Pooled one-sided t-test p < .05 **after Holm across all 24 rules**.
3. For directional rules (1-22): the net mean beats the 95th percentile of 1,000 random-direction placebos on the same entry and exit times.

## Also reported (for the income question)
Trades per year; net $ per trade on 1 MNQ micro ($2 per point at era-B prices); share of days traded; daily Sharpe of the rule on era B.

## Honest prior
Many of these were in the v22.508 setup matrix (2020-25 only: 0 of 31 survived). The two-era bar is new and stricter. A NULL here is an informative, final answer for price-only intraday rules. **No rule is tuned after results;** a rule that nearly passes is NOT rescued.
