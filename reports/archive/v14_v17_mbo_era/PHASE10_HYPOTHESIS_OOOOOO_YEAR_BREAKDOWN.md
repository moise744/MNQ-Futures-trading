# MNQ — Phase 10 — Budget-Free Diagnostic: Hypothesis OOOOOO Year-by-Year Breakdown

**Date:** 2026-08-28
**Status:** Budget-free robustness diagnostic (RESEARCH_RULES.md 0.20) — not logged against the variant budget, not a
new hypothesis. Characterizes Hypothesis OOOOOO's own already-closed SUPPORTED disposition; does not reopen it
(RESEARCH_RULES.md 0.7).

---

## Motivation

Hypothesis OOOOOO's own results disclosed a genuinely notable pattern: overnight range dominated the joint
model's own coefficient weighting in the development block, while VIX dominated in the 2024 validation
block — both remained significant throughout, but which predictor carried more of the joint model's own
explanatory power reversed substantially between the two periods. This diagnostic checks whether that
reversal is a smooth, already-visible trend within the development block itself (mirroring the pattern
already found for H_BBBBB) or a genuinely validation-block-specific event.

## Method

Reused OOOOOO's own already-built panel and dev-block-frozen z-score means/stds (unchanged, RESEARCH_RULES.md
0.11), refit the identical joint OLS regression independently within each calendar year, 2020-2024 —
matching H_BBBBB's own year-breakdown diagnostic's exact method, for direct comparability between the two
joint models.

## Result

| Year | n | VIX coef | VIX p | Overnight-range coef | Overnight-range p | R² |
|---|---|---|---|---|---|---|
| 2020 | 252 | +31.81 | 0.0000 | +39.80 | **0.0000** | 0.506 |
| 2021 | 252 | +101.34 | 0.0000 | +33.08 | **0.0000** | 0.419 |
| 2022 | 256 | +49.95 | 0.0026 | +41.17 | **0.0000** | 0.211 |
| 2023 | 257 | +40.81 | 0.0024 | +35.80 | **0.0000** | 0.155 |
| 2024 (validation) | 259 | +140.54 | 0.0000 | +25.19 | **0.0002** | 0.360 |

**Both predictors are independently significant in EVERY single year, 5 of 5** — a materially more
robust, uniform pattern than H_BBBBB's own year breakdown, where the trailing-range predictor decayed
smoothly to non-significance by 2023 (p=0.1924) and collapsed entirely by 2024 (p=0.9041). Overnight
range shows no comparable decay here — its own weakest year (2024, p=0.0002) is still far more
significant than BBBBB's own trailing-range predictor ever achieved in its own final two years.

**The disclosed dev/validation weight-reversal is explained, not as a smooth within-dev trend, but as
genuine year-to-year noise in VIX's own coefficient magnitude, against a comparatively stable overnight-
range coefficient**: overnight range's own coefficient is remarkably steady across all five years (39.8 →
33.1 → 41.2 → 35.8 → 25.2, a mild, gradual decline, nowhere near a collapse) — whereas VIX's own
coefficient swings substantially and non-monotonically (31.8 → 101.3 → 50.0 → 40.8 → 140.5, no smooth
trend at all, with its two largest values occurring in 2021 and 2024, its two smallest occurring in 2020
and 2023). **This inverts the roles from H_BBBBB's own diagnostic**: there, the "always reliable" predictor
was VIX and the "eventually decaying" predictor was MNQ's own trailing range; here, overnight range is
the comparatively stable, reliably-weighted predictor, while VIX's own contribution is the more variable
one, even though VIX itself never loses significance.

## Interpretation

Materially strengthens confidence in Hypothesis OOOOOO's own joint finding: both predictors carry
genuine, largely year-stable (for overnight range) or at least year-persistent (for VIX, despite
magnitude variability) independent information, not a fragile pooled-sample artifact. The already-
disclosed "weight reversal" between dev and validation is best read as ordinary year-to-year variability
in VIX's own coefficient magnitude landing on the high side in the single validation year checked (2024),
not evidence of any structural, regime-driven shift — a useful, tempering context for that earlier
observation. Does not change Hypothesis OOOOOO's own frozen SUPPORTED disposition (RESEARCH_RULES.md 0.7/0.20 — a
diagnostic characterizing an already-closed result, not a re-test).

## What does not change

Not logged against the MNQ variant budget (170/175 used, 5 remaining, unaffected).
