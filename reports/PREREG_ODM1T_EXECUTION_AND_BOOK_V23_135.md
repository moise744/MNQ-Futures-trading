# PREREG v23.135: ODM1-T execution (limit entry), stop-slippage stress, and the four-strategy book

**Written 2026-10-18, before running.**

## (a) Limit entry (execution only; signal and trail frozen)
- **Market (baseline):** enter at the 09:35 open; cost 1.5 MNQ pt (CFD 0.942 bp).
- **Limit:** place a limit 1 tick (0.25 pt; CFD: 0.25 pt scaled to price) better than the 09:34 close, valid for the 09:35 bar only.
  - It fills only if that bar trades **through** the limit by ≥ 1 tick (§20; no queue data).
  - Unfilled signals score 0 (a missed winner counts against the method).
  - Cost when filled: 1.1 pt (commission + exit slippage; CFD 0.69 bp).
- **Pass:** mean per **signal** higher than market entry in **both** eras, paired bootstrap one-sided p < .05 in era B.
- **Reported:** fill rate, and P&L of the missed signals under market entry (adverse-selection check).

## (b) Stop-slippage stress (robustness, not a pass test)
ODM1-T 1R era B with an extra 0.5 / 1.0 / 2.0 pt of slippage on every stop or trail exit. **Reported:** mean per trade and the breakeven slippage.

## (c) Four-strategy book (descriptive engineering, in-sample, era B 2020-25)
**Streams (one MNQ micro each; NQES1 = one MNQ against equal-notional S&P):**
- ODM1-T 1R;
- NQES1;
- CAA1 (limit-entry log);
- OER1 (overnight; owner allowed).

**Book:** daily $ summed over all weekdays, equal size and equal-risk weights (each stream scaled to the same daily sd).

**Reported:** daily Sharpe, $ per weekday, positive months, worst month, max drawdown, pairwise correlations, and the same for ODM1-T alone.

**No rescue.**
