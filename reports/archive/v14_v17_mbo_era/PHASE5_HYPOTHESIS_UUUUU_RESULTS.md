# Phase 5 — Hypothesis UUUUU Results: Low-Relative-Volume Opening Move Predicts Rest-of-Day Direction

**Result: NOT SUPPORTED — a genuine near-miss, correctly signed on validation but underpowered, not a
decisive rejection.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_UUUUU_PREREGISTRATION.md`;
no adjustment was made after seeing the validation result. Full script:
`scripts/phase5_hypothesis_uuuuu_low_volume_opening_continuation.py`.

## 1. What was tested

Whether the opening 30-minute window's own signed net move predicts the rest of that same day's own signed
net move, restricted to days where the opening window's own volume is BELOW its own 20-trading-day rolling
baseline (a construction the data itself surfaced during Discovery, reversing the originally-hypothesized
"high volume confirms" direction — see the pre-registration's own §1 for the full, honest account).

## 2. Result

| Gate | n | r | p (one-tailed, positive) | R² |
|---|---|---|---|---|
| **Gate 1 (dev, already examined during Discovery)** | 505 | **+0.1539** | 0.000260 | 0.0237 |
| **Gate 2 (validation, genuinely blind)** | 113 | **+0.0726** | 0.222387 | 0.0053 |

Gate 1 passed as already known. **Gate 2 is correctly signed** (the relationship points the same direction on
genuinely unseen 2024 data) but falls short of significance — the point estimate is roughly half the dev
block's own magnitude, and the validation subset (n=113, since only ~113 of 2024's 259 trading days fall
below the frozen dev-derived low-volume threshold) is meaningfully smaller than dev's own n=505.

## 3. Interpretation

**A genuinely informative near-miss, not a clean rejection.** The correctly-signed, non-trivial correlation
on validation (r=+0.0726) is consistent with a real but weaker/more-variable effect that this specific
sample size cannot yet confirm at the pre-registered α=0.05 threshold — the same "power-limited, not
falsified" pattern this project has already documented several times this session (e.g., RRRRR). It is also
consistent with the effect being partly a dev-block-specific artifact that only partially replicates — both
readings remain live, and this result alone cannot distinguish between them.

## 4. Disposition and next steps

**H_UUUUU is closed** at this specification, per RESEARCH_RULES.md 0.7 — the near-miss does not license adjusting the
volume-ratio threshold, the opening-window length, or the rolling-baseline window in this same round to chase
significance. A genuinely fresh, independently-motivated follow-up (e.g., pooling a longer or differently-
bounded low-volume definition, or extending the sample once more MNQ history becomes available) would be a
distinct, separately-pre-registered future candidate, not pursued here (RESEARCH_RULES.md 0.19/0.21).

**This is nonetheless the first directional (not magnitude) signal this session's search has produced that is
correctly signed on genuinely blind out-of-sample data** — a meaningfully different outcome from the clean,
uninformative null found for the unconditional opening-direction test (r=+0.04, p=0.20, no volume
conditioning) and from every other directional idea this session considered or set aside. Worth keeping in
mind as the closest lead in this specific search, even though it does not itself clear this project's own bar
for SUPPORTED.

## 5. Variant budget

1 trial logged (`H_UUUUU_low_volume_opening_continuation_mnq`, phase 5,
`dev_2020_2023_then_validation_2024`). **Cumulative count: 150/155.**
