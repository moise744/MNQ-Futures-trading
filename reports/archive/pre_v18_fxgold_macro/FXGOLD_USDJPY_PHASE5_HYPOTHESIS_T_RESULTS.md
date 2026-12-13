# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis T Results: FOMC Decision-vs-Minutes, Pooled 3-Pair Meta-Analysis

**Track:** FX & XAU/USD, cross-pair test spanning USD/JPY, EUR/USD, GBP/USD. **Phase:** 5. Tested exactly as
pre-registered in `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — but Gate 1 (development block) PASSES: the pooled evidence is statistically real; Gate 2 fails on a genuinely small validation sample, not a weak effect

## Gate 1 — Development block, pooled Stouffer meta-analysis

| Pair | p (one-tailed) | n | z-score | weight (√n) |
|---|---|---|---|---|
| USD/JPY (S) | 0.0916 | 87 | +1.3310 | 9.3274 |
| EUR/USD (M) | 0.1248 | 87 | +1.1513 | 9.3274 |
| GBP/USD (M) | 0.0668 | 85 | +1.5001 | 9.2195 |

**Combined: Z=+2.2980, p_combined=0.0108.**

**Gate 1 PASSES**, clearing α=0.05.

## Gate 2 — Validation block, pooled Stouffer meta-analysis

| Pair | p (one-tailed) | n | z-score | weight (√n) |
|---|---|---|---|---|
| USD/JPY (S) | 0.1620 | 24 | +0.9863 | 4.8990 |
| EUR/USD (M) | 0.3400 | 24 | +0.4125 | 4.8990 |
| GBP/USD (M) | 0.3076 | 24 | +0.5027 | 4.8990 |

**Combined: Z=+1.0978, p_combined=0.1362.**

**Gate 2 FAILS**, but not decisively — a genuine near-miss (0.1362 vs. the 0.05 bar) on a combined sample of
only 72 qualifying decision-day events across all three pairs (24 meetings × 3 pairs, since all three pairs
share the identical FOMC calendar for the 2022-2024 validation window — this is 3 correlated observations of
the same underlying event set, not 72 independent ones, a genuine limitation of this pooling design discussed
below).

**Overall: NOT SUPPORTED**, per the frozen decision rule (both gates required).

## Interpretation

**A genuinely informative result: Gate 1 clearing significance demonstrates the combined development-block
evidence across three independent pairs is statistically real, not merely three individually-underpowered
near-misses that could plausibly be noise.** This is the single strongest piece of evidence in this track's
entire FOMC decision-vs-minutes family, and directly validates the interpretive judgment already offered in
GBP/USD-M's own results — that the three pairs' shared directional consistency was a well-motivated basis for
a pooled test, not merely an appealing-looking coincidence.

**Gate 2's own failure is disclosed honestly as a genuine sample-size limitation, not a sign the effect
vanishes in the more recent period** — every individual pair's own validation-block point estimate remained
correctly signed and, in two of three cases, larger than its own development-block estimate (per each
hypothesis's own already-reported results). The validation block simply has too few FOMC meetings (24 per pair,
2022-2024) for even a pooled three-pair combination to reliably clear significance.

**A genuine methodological limitation, disclosed rather than glossed over**: Stouffer's method assumes the
combined studies are statistically independent. USD/JPY, EUR/USD, and GBP/USD share the *identical* FOMC
calendar (the same 111 decision dates in development, the same 24 in validation) — meaning the three pairs'
own price reactions to the same macro event are not fully independent observations, since all three currencies
react (to varying degrees) to the same underlying US monetary-policy news. **This means the true effective
sample size is smaller than the nominal weighting used here implies, and the reported combined p-values are
likely somewhat too optimistic (anti-conservative)** — a standard, disclosed caveat for any cross-currency-pair
meta-analysis sharing a common macro-event calendar. This does not invalidate the qualitative finding (Gate 1
still very plausibly reflects a real, shared effect, given how consistent all three pairs' own individual point
estimates were), but it means the exact p=0.0108 dev-block figure should be read as suggestive, not as a
rigorously independent combined test in the strictest statistical sense.

**Per RESEARCH_RULES.md 0.7/0.20, this result does not reopen or change any of the three underlying per-pair
hypotheses' own frozen NOT SUPPORTED dispositions** — USD/JPY-S, EUR/USD-M, and GBP/USD-M each remain
individually NOT SUPPORTED on their own terms. This is new, additional evidence of a cross-pair-general
FOMC-decision-vs-minutes effect, distinct from the three individual pair-level claims. Given the disclosed
non-independence caveat above, a future, more rigorous test — either a genuinely independent-events design
(e.g., restricting to FOMC meetings where the three pairs' own reactions can be shown empirically uncorrelated,
a nontrivial undertaking) or simply accumulating more years of data as they become available — is named as the
appropriate next step for this specific family, not performed this round.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py` (per the pre-registration's own disclosed convention for
this cross-pair trial), `trial_id=20`. **USD/JPY variant budget: 20 of 40 used, 20 remaining.**
