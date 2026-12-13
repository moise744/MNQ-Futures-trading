# PREREG v23.127: (a) the VRP state rebuilt with VXN; (b) the ODM1 auction-share mechanism test

**Written 2026-10-17, before running.** VXN comes from the CBOE free history (`data/cboe/VXN_History.csv`, 2009-2026). The older `data/external_macro/vxn_daily_full_history.csv` is from Yahoo and is NOT used (owner rule).

## (a) VRP-VXN: a new variant, labelled as such
- **Why it was created:** v23.126 used VIX (S&P-implied) against Nasdaq-100 realised vol, a disclosed mismatch. This variant was created after seeing v23.126's null.
- **Correction:** the multiple-testing correction pools it with v23.126 (Holm across 4 tests: v23.126 T1/T2 and this T1/T2).
- **Definitions and pass rules:** identical to v23.126 except VXN replaces VIX.

## (b) Auction share: ODM1 mechanism (§17 stage E)
- **Measure:** on frozen ODM1 days, share = (09:30 open → 09:30 close move) / (09:30 open → 09:34 close move) = M.
- **Groups:**
  - AUCTION = share at or above the causal median (median of the prior 120 ODM1 days in the same era);
  - BUILD = below it.
- **Theories:**
  - auction-imbalance under-absorption predicts AUCTION > BUILD;
  - continuous order-flow momentum predicts BUILD > AUCTION.
- **Test:** two-sided.
- **Pass:** the ODM1 net difference (AUCTION − BUILD) has the same sign in all 4 sub-periods, and the two-sided Welch p < .05.
- **What a pass would mean:** mechanism evidence only. A filter based on it would be a new candidate, testable only on forward data.

**Frozen-quote check:** applied. **No rescue.**
