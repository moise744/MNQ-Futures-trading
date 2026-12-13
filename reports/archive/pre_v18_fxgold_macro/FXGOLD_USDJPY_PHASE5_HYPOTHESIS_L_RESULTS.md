# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis L Results: Extreme Single-Day Move Reversal

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_L_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block a genuine near-miss with a large effect size but small sample; validation wrong-signed on an even smaller, largely uninformative sample

## Gate 1 — Development block (2008-2021)

Threshold (frozen from this block, 99th percentile of |daily return|): 0.02006 (≈2.0%). 44 qualifying extreme
days out of 4,361 total (≈1.0%, as expected by construction). r=−0.2503, p=0.0876 — correctly signed
(predicted negative) and a genuine near-miss with a **substantively large effect size** (a correlation
magnitude well above what most macro-predictor hypotheses in this track have shown), but the small sample
(n=44) leaves it short of the pre-registered α=0.05 threshold, with a wide confidence interval
(CI=[−0.5141, +0.0452]) that comfortably contains zero.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), using the same dev-block-frozen threshold

Only 7 qualifying extreme days out of 939 total — a genuinely thin sample, expected given the rarity of the
qualifying condition (≈1% of days) applied to a shorter 3-year window. r=+0.0966, p=0.7536 — **wrong-signed**,
though with a sample this small (n=7) and a correspondingly enormous confidence interval
(CI=[−0.7690, +0.7262]) essentially spanning the entire plausible range, this result carries very little
evidentiary weight in either direction.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely underpowered, inconclusive-leaning result, not a decisive rejection** — distinguished honestly
from decisive-null hypotheses elsewhere in this track (e.g. Hypothesis G's own clean r≈0 COT-positioning
result). The development block's own effect size (r=−0.25) is large enough that, with a genuinely larger
sample, this construction could plausibly reach significance — but by definition, a "top 1% of days" threshold
produces a rare-event sample that even a 14-year development block cannot fully compensate for, and the
validation block's own 3-year window produces far too few qualifying days (n=7) to say anything meaningful.
This mirrors, structurally, this track's own already-documented finding for Hypothesis H (COT tail-extremity):
a genuinely rare-event construction applied to a data source/window that simply does not contain enough
qualifying events to power a confident test, a structural limitation of the design rather than of the
underlying mechanism's own reasoning.

**Disclosed honestly, not treated as a hidden success**: the dev-block near-miss, on its own, is exactly the
kind of noisy-but-suggestive result this project's own discipline (RESEARCH_RULES.md 0.7) treats as inconclusive rather
than as evidence — reported plainly, not spun as a promising finding requiring only "a bit more data" to
confirm. A genuinely different design that trades some specificity for statistical power — a less extreme
threshold (e.g., top 5% rather than top 1% of days, yielding a larger qualifying sample at the cost of testing
a less extreme population) — would be a legitimate, distinct future hypothesis (RESEARCH_RULES.md 0.19, a different
threshold applied after seeing this result would be a new hypothesis, not a re-specification of this one, named
here as a candidate rather than tested).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=12`. **USD/JPY variant budget: 12 of 40 used,
28 remaining.**
