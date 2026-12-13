# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis II Results: CFTC Asset Manager Positioning — Real-Money Trend-Confirmation Channel

**Pre-registered as:** `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_II_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED.** A clean, essentially exact-zero null on the development block; a weak, non-significant lean in
the predicted direction on validation.

## Result

| Gate | Block | n | r | p | Significant? | Correctly signed (positive)? |
|---|---|---|---|---|---|---|
| 1 | Dev 2011-2021 | 547 | **−0.0118** | 0.8488 | No | **No** |
| 2 | Validation 2022-2024 | 157 | **+0.0798** | 0.3292 | No | **Yes** |

Gate 1 is essentially exact zero and wrong-signed — the predicted trend-confirmation/continuation relationship
(extreme Asset Manager positioning predicting continued movement in the same direction) shows no trace across
11 years of weekly data. Gate 2 is correctly signed with a somewhat larger point estimate, but far from
significance at n=157.

## Interpretation

**No detectable relationship between Asset Manager positioning extremity and forward GBP/USD returns, in
either the continuation direction predicted here or (implicitly) the contrarian direction already tested and
also rejected for Leveraged Money positioning on this pair.** This is a genuinely different, and cleaner,
failure shape than several of this track's other CFTC-positioning results (which showed genuine near-misses or
even significant-but-wrong-signed results for Leveraged Money — e.g., EUR/USD's own Hypothesis D, a
significant continuation effect in the OPPOSITE direction from what the original contrarian theory predicted).
Combined with the already-closed Leveraged Money family's own three-way-divergent picture, this adds a further
data point suggesting CFTC positioning data — across both trader classifications now tested — does not carry
a simple, generalizable 1-week-forward predictive relationship for GBP/USD, at least not at this construction
(52-week z-score, weekly resolution).

## Cross-pair replication — deliberately NOT pursued this round

Given the essentially exact-zero development-block result and no genuine near-miss on either gate, replicating
on EUR/USD (4 of 40 remaining) or USD/JPY (2 of 40 remaining, reserved for very-high-confidence candidates
only) is not well-motivated (RESEARCH_RULES.md 0.21) — a disclosed, deliberate budget-conservation judgment call,
matching the precedent already established for USD/JPY-KK and EUR/USD-HH/JJ this session.

## Variant budget

`FXGOLD_GBPUSD_II_cot_assetmgr_continuation`, trial_id 35, phase 5. GBP/USD variant budget: **35 of 40 used, 5
remaining.**
