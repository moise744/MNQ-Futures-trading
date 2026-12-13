# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis KK Results: Weekly Own-Return Time-Series Momentum

**Pre-registered as:** `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_KK_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED.** Wrong-signed on both gates — if anything, a weak lean toward reversal, not momentum.

## Result

| Gate | Block | n | r | p | Significant? | Correctly signed (positive)? |
|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 730 | **−0.0522** | 0.1590 | No | **No** |
| 2 | Validation 2022-2024 | 155 | **−0.0296** | 0.7148 | No | **No** |

Gate 1 is wrong-signed with a modest magnitude — not a genuine near-miss in the predicted direction, but not
an exact-zero null either; if anything, a weak lean toward short-horizon **reversal** rather than momentum
continuation. Gate 2 is wrong-signed too, weaker still and far from significance.

## Interpretation

**Time-series momentum, as classically documented in the academic literature (typically at monthly-to-
quarterly horizons across asset classes), does not appear at the weekly horizon for GBP/USD in this sample —
if anything, the data leans mildly the opposite way.** This is consistent with a separate strand of the
literature specifically distinguishing short-horizon FX return behavior (often associated with reversal —
bid-ask bounce, dealer inventory effects, and short-term overreaction/correction dynamics) from the
longer-horizon momentum effect the original time-series-momentum literature primarily documents. This
hypothesis deliberately tested the weekly horizon (matching this track's own already-established weekly-
cadence convention for several other predictors, e.g. the CFTC positioning family) rather than a longer
monthly/quarterly one — a natural, distinct future candidate, not tested here (RESEARCH_RULES.md 0.19).

**This is the first raw-price-based (as opposed to macro/cross-asset/positioning-based) mechanism tested on
this track**, closing out a genuinely new mechanism-type category with a clean, if unremarkable, result.

## Cross-pair replication — deliberately NOT pursued this round

The wrong-signed, modest-magnitude result on both gates does not present a genuine near-miss to motivate
spending EUR/USD's own scarce remaining budget (3 of 40) — matching the established precedent of skipping
replication for unremarkable results this session (RESEARCH_RULES.md 0.21). USD/JPY's own budget is fully exhausted
regardless. A longer-horizon (monthly) version of this same momentum test, matching the academic literature's
own more typical horizon, is named as a distinct, potentially better-motivated future candidate.

## Variant budget

`FXGOLD_GBPUSD_KK_weekly_momentum`, trial_id 37, phase 5. GBP/USD variant budget: **37 of 40 used, 3
remaining.**
