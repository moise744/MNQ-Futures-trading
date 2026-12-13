# PREREG v23.168: does CAA1's mechanism exist in FX majors and gold? (owner: "continue and continue")

**Written 2026-10-18, before any FX or gold CAA1 event outcome was computed.**

**Why:**
- CAA1 (heavy volume at the prior day's high/low → continuation through the level, 15-minute hold) has strong internal support on MNQ: placebo levels fail and robustness holds (v23.41, v23.53). But it has no external replication (BTC failed narrowly, v23.57).
- FX majors and gold are new, liquid 24-hour markets with a clear prior-day high/low, and they have never been tested.
- A pass would be (a) external evidence for the mechanism and (b) a possible new tradable edge.

**Data:**
- Dukascopy 1-minute bid + spread + broker volume (tick volume, broker-specific, labelled §6): 7 USD majors (FX project corpus) and XAU/USD (gold corpus).
- **2015-2023**, in 4 sub-periods: 2015-17 / 2018-19 / 2020-21 / 2022-23.
- 2024-26 are not loaded.

**Construction** (the CAA1 rule verbatim via `engine.live_signals.find_absorption_tests_causal`; parameters copied from MNQ, nothing tuned):
- **Trading day:** 17:00 → 17:00 New York (FX convention). Prior-day high/low come from the previous trading day.
- **vol_ratio** = bar volume / mean volume of the prior 20 trading days' bars (shifted). The heavy-volume threshold = the trailing 40-day 2/3 quantile of vol_ratio (shifted): the same as the BTC replication.
- **Event:** the bar's high comes within the MNQ tolerance fraction of the prior-day range below the prior high (resistance test → long), or the mirror at the prior low (→ short), on a heavy-volume bar. At most one per side per day.
- **Trade:** enter at the event bar's close (long buys the ask, short sells the bid). Exit 15 minutes later at that bar's close (opposite side).
- Excluded:
  - events between 16:45 and 17:15 NY (rollover);
  - exits that cross the trading-day boundary.
- **Costs:**
  - FX: measured spreads at entry and exit + 0.2 pip;
  - gold: measured spreads + $0.10.

**Tests:**
- **B1 economic:** pooled across all 8 instruments, mean net bp > 0, one-sided p < .05 with day-level clustering (per-day mean), and net > 0 in all 4 sub-periods.
- **B2 mechanism:** REAL gross > 0, and REAL gross beats every shifted-level placebo (levels moved by ±0.25 and ±0.5 of the prior range) pooled and in both eras (2015-19 and 2020-23).

**Reported, not gated:** per instrument (gross, net, n) with Holm across the 8 instruments; by year; by side.

**If B1 passes:** freeze it as CAA1-X, run a power check, then a one-shot on 2024-25.
**If only B2 passes:** the mechanism is supported but EXECUTION-LIMITED.

**No rescue; no parameter changes.**
