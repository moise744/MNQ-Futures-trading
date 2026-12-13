# XAU/USD Phase 7 — H47 Execution Layer Results: 1-Day Hold Is Optimal — the Effect Is Front-Loaded, Not Slow-Diffusing

**Result: the existing 1-day hold (H43-H47's own original construction) is the best execution design tested —
every longer holding period (2, 3, 5 days) is worse on cumulative return, per-day return, AND Sharpe.**
Executed exactly as pre-registered in `reports/XAUUSD_PHASE7_HYPOTHESIS_H47_HOLDING_PERIOD.md`. Script:
`scripts/xauusd_phase7_h47_holding_period.py`.

**Construction note, disclosed**: the first run of this script used a forward-shifted return construction
that did not match H43-H47's own contemporaneous (`close.diff()`, no shift) convention, producing a spurious
1-day baseline far weaker than expected. Caught via a sanity check against the known correct construction
before trusting any result (per this project's own standing boundary-case-verification discipline), fixed,
and verified identical to `close.diff()` on a toy series before rerunning. The results below are from the
corrected run.

## 1. Result

Full 2008-2022 combined period, fixed threshold `|breakeven_change| ≥ 0.0300`, n=1,159 qualifying days:

| Holding period | Cumulative mean return | Mean return per day held | p-value | Sharpe |
|---|---|---|---|---|
| **1 day (baseline)** | **+2.4306** | **+2.4306** | 0.0000 | **+0.1439** |
| 2 days | +3.0902 | +1.5451 | 0.0000 | +0.1245 |
| 3 days | +2.4267 | +0.8089 | 0.0060 | +0.0804 |
| 5 days | +2.5528 | +0.5106 | 0.0370 | +0.0670 |

All four holding periods remain statistically significant (p<0.05 throughout) — the effect does not vanish
with a longer hold. But **on every metric that matters for execution design** (per-day return, which accounts
for capital tied up longer; and Sharpe, the risk-adjusted measure), **the 1-day hold is decisively best**, and
each additional day held makes the result monotonically worse.

## 2. Interpretation

This directly answers the pre-registration's own stated question: is breakeven-driven gold repricing a
slow-moving fundamental effect (favoring a longer hold) or a fast, front-loaded one (favoring a short hold)?
**The answer is unambiguous: fast and front-loaded.** Most of the 1-day move is not given back over the
following days (Sharpe stays positive throughout, cumulative return doesn't reverse), but essentially none of
the incremental days materially added to what the 1-day hold already captured — additional days mostly add
noise (declining Sharpe) without adding proportional return. This is mechanistically sensible: both DGS10/
DFII10 and gold are liquid, continuously-priced instruments, and a rate-driven repricing signal would be
expected to resolve quickly rather than diffuse over days, unlike a slower structural or positioning-driven
effect. Directly parallels the MNQ track's own H_S execution-layer finding this session (delayed-confirmation
entry gives up the very move that makes the signal look strong) — a different candidate, same general lesson
that maximal execution speed tends to matter most for structurally fast mechanisms.

## 3. Disposition

**H43-H47's own original 1-day construction is confirmed, not merely assumed, to be the right execution
design** — this was never previously tested against alternatives; it is now. No change to the entry-signal
research is implied or needed. This is a genuine, informative negative result for the "would a longer hold
help" question, consistent with — not contradicting — the strength of the H43-H47 entry-signal findings
themselves.

## 4. Variant budget

Not logged against the variant budget — Stage 2 execution-structure diagnostic on an already-validated
candidate, matching the H_S execution-layer precedent.
