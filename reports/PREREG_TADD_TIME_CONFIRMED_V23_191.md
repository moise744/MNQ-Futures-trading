# PRE-REGISTRATION v23.191: ODM1-T-ADD with a time-confirmed add (TT-ADD)

Written 2026-10-19, before any TT-ADD number is computed.

**Motivation.**
- v23.190: ODM1-T-ADD (T-ADD) has long losing streaks (22 / 17 trades). Many are add-days that end at breakeven, a small net loss after the second unit's cost.
- v23.138: ODM1-T trades that survive past 30 minutes carry the profit. Stops within the first 30 minutes lose.
- Delaying the add until the trade has proven itself in time should cut those breakeven add-losses. The price is adding later, at a worse price.

**Rule TT-ADD.**
- Frozen ODM1-T entry, stop and trail, unchanged.
- Add one equal unit at the next minute's open after the **first 1-minute close that is at least +1R from entry AND at or after 10:05 NY** (bar index ≥ E0 + 30, i.e. 30 minutes after entry).
- Only one add. Both units share the trail and the 15:59 exit. Same costs as v23.183.
- **Base risk:** chosen for equal average exposure with ODM1-T at 5%, i.e. 5% / (1 + era-A add rate of TT-ADD), rounded to 0.1%.

**Comparison:** TT-ADD vs T-ADD at 3.5% (the current candidate), using the v23.184 Monte Carlo (36 months from $200, whole-month bootstrap, 10,000 paths).

**Selection (era A, 2012-19).** TT-ADD median ≥ T-ADD median AND ruin ≤ T-ADD ruin + 1pp.

**Validation (era B, 2020-25).** The same test. PASS only if both eras pass.

**Also reported (not gates):**
- realistic edge (−0.06R per unit);
- longest losing streak in actual order;
- share of add-days that end ≤ 0.

**Disclosure.** Era B has already been looked at for the add family (v23.183-v23.190), so era B is not untouched. Any result is forward-only. A FAIL is logged as a NULL with no rescue (no 15/45/60-minute sweep).
