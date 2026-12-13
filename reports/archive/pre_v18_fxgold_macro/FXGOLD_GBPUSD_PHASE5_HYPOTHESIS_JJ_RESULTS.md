# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis JJ Results: Chicago Fed National Activity Index (CFNAI) — Broad Composite Discount-Rate Channel

**Pre-registered as:** `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED** per the frozen two-gate rule — a genuine wrong-signed near-miss on development, alongside an
independently significant, correctly-signed validation-block pass.

## Result

| Gate | Block | n | r | p | Significant? | Correctly signed (negative)? |
|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 167 | **+0.1431** | 0.0651 | No | **No** |
| 2 | Validation 2022-2024 | 35 | **−0.3369** | **0.0478** | **Yes** | **Yes** |

Gate 1 fails — the correlation is a genuine near-miss in magnitude (p=0.0651, close to the α=0.05 bar) but
points the **wrong direction** (positive, not the predicted negative): over 2008-2021, above-trend CFNAI
readings weakly, non-significantly associated with GBP/USD *rising*, not falling. Gate 2 passes on its own
terms — a materially larger, correctly-signed, independently significant effect in validation (r=−0.3369,
p=0.0478, though at n=35 months this is a comparatively small and not extremely convincing sample). Per the
frozen decision rule, Gate 2's own pass does not rescue Gate 1's failure — overall **NOT SUPPORTED**.

## Interpretation

**A further instance of this track's own recurring "development fails / validation passes" pattern**, already
extensively documented for several of USD/JPY's own yield/oil/calendar hypotheses and traced there to USD/JPY's
own confirmed 2022-2024 macro-anomalous regime. This is the first time a discount-rate-channel predictor has
shown this specific shape on GBP/USD, and the first time this shape has appeared with a genuinely wrong-signed
(not merely non-significant) development-block near-miss — a materially less reassuring pattern than a clean
"weak-then-strengthening" shape would be, since the sign itself flips between blocks rather than merely
gaining power. This raises, without resolving, a real methodological caution similar to the ones already
disclosed for USD/JPY's own comparable results: a single unusual 3-year validation window (already
independently confirmed macro-anomalous for USD/JPY; not separately confirmed for GBP/USD specifically) can
make a broad composite indicator like CFNAI appear forward-predictive in that window without this necessarily
reflecting a stable, regime-general relationship.

## Cross-pair replication

Given the genuine (if imperfect — wrong-signed on dev) interest of this result, and per this session's own
established practice of resolving ambiguous single-pair results via replication where budget allows,
replication on EUR/USD (4 of 40 remaining) is pursued in the same round. USD/JPY (2 of 40 remaining, reserved
for very-high-confidence candidates only) is not spent on this replication given its own critical scarcity —
if EUR/USD's own result is compelling, a future session with a materially different USD/JPY-budget picture
could revisit.

## Variant budget

`FXGOLD_GBPUSD_JJ_cfnai_composite_activity`, trial_id 36, phase 5. GBP/USD variant budget: **36 of 40 used, 4
remaining.**
