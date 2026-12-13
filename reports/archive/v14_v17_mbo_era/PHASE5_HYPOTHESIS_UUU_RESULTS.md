# MNQ Phase 5 — Hypothesis UUU Results: NOT SUPPORTED — Weak, Wrong-Signed Null

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_UUU_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_uuu_mbo_short_horizon_ofi.py`. First trial this session using actual trade-level
MBO order-flow data (not OHLCV-derived) at a short (5-minute) horizon.

## 1. Result

Dev block (full-year 2020 MBO, 314 daily files, 8,351 total qualifying-window signals), frozen top-decile
`|ofi|` threshold (≥0.1433):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | 836 |
| Gate 1 correlation (abs_ofi vs. trade return, predicted POSITIVE) | r=−0.0200, p=0.4000 |
| Gate 2 (sequential, n=836) mean edge | +0.0532 pts, p=0.9000, well short of the 0.5pt floor |
| Stop-hit rate | 26.7% |

**Gate 1: weak and wrong-signed** (predicted positive, came back slightly negative, not remotely significant).
**Gate 2 is essentially zero.** Per the pre-registration, the 2026 (Jan-May) validation block was correctly not
touched.

## 2. Interpretation

No evidence that short-horizon (5-minute) MBO order-flow imbalance predicts the following 10 minutes' MNQ
return, at this specific construction. This is a genuinely different data type from every other candidate
tested this session (actual trade-level buy/sell aggressor volume, not OHLCV-derived), and it still comes back
null — consistent with, and extending, this project's own prior finding that full-session daily-granularity OFI
also showed no forward-predictive relationship (`MBO_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`). Together,
these two results (daily-horizon and now 5-minute-horizon OFI, both null) suggest MNQ's own order flow
composition — at least as directly observable from this project's owned MBO corpus — does not carry a
detectable short-horizon directional signal at either timescale tested so far, not merely that one specific
horizon happened to miss it.

The notably low stop-hit rate (26.7%, versus SSS's 50.0% and TTT's 66.4% in this same small-stop/1-minute
family) is a descriptive curiosity, not evidence of anything — it reflects that this trial's own stop (the
signal window's own opposite extreme) was typically a wider level relative to the subsequent 10-minute price
action than either of the two OHLCV-pattern-based stops in SSS/TTT, not a sign of the underlying signal being
"better" (Gate 1/2 show clearly it is not).

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule. Not chased with a different bin width, holding horizon, or
threshold per RESEARCH_RULES.md 0.7's discipline. Completes this project's own MBO order-flow investigation across two
genuinely distinct horizons (daily, now 5-minute), both null.

## 4. Variant budget

MNQ trial, spending 1 of 8 remaining. **MNQ track: 98 of 105 used, 7 remaining.**
