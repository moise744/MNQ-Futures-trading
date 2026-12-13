# MNQ — Phase 10 — Hypothesis KKKKK: CPCV Robustness Diagnostic

**Date:** 2026-08-23
**Status:** Budget-free Phase 10 diagnostic on an already-closed hypothesis (RESEARCH_RULES.md 0.7/0.20) — not a new
Stage 1 trial, not logged against the MNQ variant budget.

---

## 1. Purpose

Hypothesis KKKKK (`PHASE5_HYPOTHESIS_KKKKK_RESULTS.md`) closed NOT SUPPORTED but with a genuine near-miss —
correctly signed, materiality-clearing (mean +1.8716pt vs. the 0.5pt floor), but not statistically significant
(p=0.2133). Matching this project's own established precedent for characterizing a near-miss (Hypotheses XXX,
YYY, RRRR, and others), this report runs a CPCV path-stability check and a year-by-year breakdown on the same
already-closed dev-block series — a diagnostic, not a re-test; KKKKK's own frozen NOT SUPPORTED disposition is
unaffected regardless of what this finds.

## 2. CPCV path-stability result

8 chronological groups, all C(8,2)=28 combinatorial 2-group paths:

| Metric | Value |
|---|---|
| Mean of path means | +1.88pt (full-sample: +1.87pt — consistent) |
| Std of path means | 2.58pt |
| Min/Max path mean | −3.29pt / +4.98pt |
| Fraction of paths with mean > 0 | 75.0% |
| Fraction of paths individually significant (p<0.05) | **0.0%** |
| Fraction of paths meeting BOTH significant+material | **0.0%** |

**A genuinely weak robustness profile — closer to this project's own "fragile" tier (e.g. the FX & XAU/USD
track's own DFII10 real-yield family, which showed as low as 0% path-level significance in one pair) than its
"stable" tier (e.g. the CFNAI or FOMC-decision-vs-minutes families, which showed 100% leave-one-out sign
stability).** The direction is reasonably consistent (75% of paths positive) but **not one single
combinatorial sub-sample independently clears significance** — the full-sample p=0.2133 is not merely "one
unlucky draw away from significance," it reflects a genuinely unstable underlying signal across sub-periods.

## 3. Year-by-year breakdown

| Year | n | Mean | p |
|---|---|---|---|
| 2020 | 210 | −0.76pt | 0.6500 |
| 2021 | 69 | +2.36pt | 0.5970 |
| **2022** | **213** | **+4.73pt** | **0.0800** |
| 2023 | 22 | −2.20pt | 0.7110 |

**The near-miss is substantially concentrated in 2022 specifically** — by far the largest, most encouraging
single-year result (n=213, the largest single-year sample, mean nearly 2.5× the full-sample average, the only
year individually approaching significance), while 2020 and 2023 are wrong-signed and 2021 is weak. **2022 is
already independently confirmed, elsewhere in this project, as a genuine statistical outlier for MNQ**
(elevated realized volatility relative to every other year in the sample — the same year already found to
drive the WWW/XXX Bollinger-touch family's own analogous near-miss, `PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md`,
and the H_S value-area strategy's own documented volatility-regime concentration). This is now the **third**
independent construction in this project's history whose own near-miss traces substantially to 2022's own
anomalous character, a recurring, informative pattern.

## 4. Honest conclusion

**KKKKK's own near-miss does not look like a robust, broadly-distributed edge that merely fell short on
power** — it looks like a concentration in one already-known-anomalous year, combined with genuinely weak
combinatorial path-level significance. This meaningfully tempers, without formally changing, how this
near-miss should be read relative to the frozen NOT SUPPORTED disposition (RESEARCH_RULES.md 0.7/0.20 — a diagnostic
characterizes an already-closed result, it does not reopen it). A future, genuinely fresh, independently
pre-registered volatility-regime-conditioned variant of this construction (mirroring the same reasoning already
named as a legitimate future step for the WWW/XXX family) would be the appropriate way to pursue this further,
not performed here.
