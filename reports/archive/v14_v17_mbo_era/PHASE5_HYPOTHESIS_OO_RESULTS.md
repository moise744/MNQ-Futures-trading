# Phase 5 — Hypothesis OO Results: Turn-of-Month Effect — NOT SUPPORTED

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_OO_PREREGISTRATION.md`. Full console output and script:
`scripts/phase5_hypothesis_oo_turn_of_month.py`.

## 1. What was tested

47 turn-of-month occurrences (one per month boundary, 2020–2023 development block) — the last trading day of
each month plus the first 3 trading days of the next, a single cumulative-return bet per occurrence per Ariel
(1987)'s own standard definition.

## 2. Result

| | n | mean | p | CI |
|---|---|---|---|---|
| Primary (TOM windows) | 47 | +49.02 pt | 0.3864 | [−64.52, +152.17] |
| Descriptive baseline (all non-overlapping 4-day windows) | 257 | +27.81 pt | — | — |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** — the point estimate clears the 8.0pt
materiality floor (4× the session-standard single-day floor) and is directionally above the all-window baseline
(+49.02 vs +27.81, consistent with the literature's claimed direction), but p=0.3864 is far from significant and
the confidence interval is wide and straddles zero comfortably. With only 47 independent occurrences (one per
month, an inherent ceiling for this specific mechanism's own natural cadence — this is not an underpowered
choice, it's the maximum available bet count the mechanism itself permits over a 4-year sample), this test has
genuinely limited power relative to MNQ's own day-to-day dispersion.

## 3. Regime breakdown (descriptive)

Notably inconsistent across years, unlike Hypothesis NN's uniform-but-insignificant lean: 2020 (+131.15, p=0.15)
and 2023 (+145.70, p=0.11) strongly positive; 2021 (−46.58, p=0.74) and 2022 (−26.15, p=0.86) negative. This
sign-flipping across years — rather than a small-but-consistent lean — is itself informative: it argues the
positive pooled point estimate is more likely driven by two strong years than by a stable, recurring monthly
mechanism, and is a materially weaker case for "real but underpowered" than NN's own regime breakdown was.

## 4. Interpretation

**Established fact**: no statistically distinguishable turn-of-month effect in MNQ over this sample. The
literature's classic mechanism (systematic pension/401k contribution flow concentrated at month boundaries) may
still be real in the broader cash-equity market this project's own MNQ instrument tracks, but is not detectable
here at a scale or consistency this project's own standards can certify, with only 47 independent monthly
observations and a year-by-year pattern that flips sign rather than holding steady. This is consistent with the
staleness gate (0.7) applied to a genuinely famous, decades-old calendar anomaly — precisely the kind of widely
known pattern that would be expected to have been arbitraged toward insignificance in a liquid, heavily-traded
instrument like Nasdaq-100 futures by the time this project's retail-scale research could test it.

## 5. Disposition

**Closed as NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** The sign-flipping regime breakdown gives less reason
than usual to suspect a real-but-underpowered effect being missed — not a priority candidate for further
variants absent genuinely new evidence (0.21).

## 6. Variant budget

Trial logged: `hypothesis_id="H_OO_turn_of_month_effect"`, trial_id 69, phase 5. Genuine MNQ trial count now
**66 of 75, 9 remaining.**
