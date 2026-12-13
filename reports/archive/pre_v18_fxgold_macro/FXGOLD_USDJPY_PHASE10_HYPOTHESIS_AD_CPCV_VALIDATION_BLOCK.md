# FX & XAU/USD Track — USD/JPY Phase 10: CPCV Path-Stability Diagnostic on Hypotheses A and D's Own Validation-Block Correlations

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Budget-free diagnostic — NOT logged against the variant budget**,
matching the MNQ track's own established precedent for this exact kind of robustness check (e.g. Hypothesis
XXX's own CPCV diagnostic on its dev-block signal). Motivated directly by the methodological caution raised in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_D_RESULTS.md`: two genuinely different predictors (10-year yield in
Hypothesis A, WTI oil in Hypothesis D) both showed a significant, correctly-signed effect specifically in the
2022-2024 validation block despite failing (A) or being wrong-signed (D) on the development block — raising a
concern that this might reflect one dominant, shared multi-year dollar-uptrend regime rather than two
genuinely independent, robust relationships.

## Method

Combinatorial Purged Cross-Validation (CPCV) applied to each hypothesis's own already-computed validation-block
(2022-2024) correlation: the 715-day sample is split into 8 contiguous groups, and the correlation is
re-computed independently across all C(8,2)=28 possible 2-group combinations. If a pooled correlation is
genuinely stable across the sub-period, most combinatorial paths should show the same sign and a meaningful
fraction should remain independently significant. If it is instead driven by one narrow, dominant sub-period
(consistent with a single sustained-trend artifact), significance should concentrate in specific path
combinations rather than spreading across the full date range.

## Results

**Hypothesis A (DGS10 10-year yield)**: pooled r=+0.0922, p=0.0280 (matches the original Hypothesis A results
report). Across 28 combinatorial paths: **85.7% same-signed as the pooled result, but only 10.7% (3/28) both
significant AND correctly signed.** The significant paths do span nearly the full validation block
(2022-01-03 to 2024-08-13), which is reassuring against a single narrow-window artifact — but the low
proportion of independently significant paths shows the pooled "significant" finding is genuinely fragile at
sub-sample sizes, consistent with a real-but-weak or noise-diluted effect rather than a robust one.

**Hypothesis D (WTI oil)**: pooled r=+0.1137, p=0.0000. Across 28 combinatorial paths: **92.9% same-signed,
and 39.3% (11/28) both significant AND correctly signed** — materially more robust than Hypothesis A's own
result. The significant paths span the entire validation block (2022-01-03 to 2024-12-30), not a narrow
sub-window.

## Interpretation

This diagnostic **partially refutes, rather than confirms, the "single dominant trend artifact" concern** for
Hypothesis D specifically: if the oil/USD-JPY correlation were purely an artifact of one sustained multi-year
co-trending period, combinatorial sub-sampling would be expected to show much weaker path-level robustness
(many near-zero or sign-flipping paths) than the 92.9%-consistent, 39.3%-independently-significant pattern
actually found, spread across the full block rather than concentrated in one segment. Hypothesis A's own
relationship, by contrast, shows meaningfully weaker within-block robustness (only 10.7% of paths
independently significant), consistent with either a genuinely weaker underlying effect or one more diluted by
noise at smaller sample sizes.

**This does not change either hypothesis's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7 — a
diagnostic characterizes an already-closed result, it does not reopen it) and does **not** itself constitute or
license a new hypothesis test. It does, however, meaningfully sharpen the earlier blanket caution: the "shared
2022-2024 macro regime" concern appears more applicable to Hypothesis A's own weak, fragile validation-block
signal than to Hypothesis D's own comparatively more path-stable one. **A genuinely new, freshly pre-registered
hypothesis specifically testing the oil→USD/JPY relationship on its own dedicated split** (rather than reusing
Hypothesis D's own already-spent validation-block look) is named here as the well-motivated next step this
diagnostic points toward — not tested in this same session, since Hypothesis D's own validation block has
already been examined and any further look at that specific data would itself require a fresh, properly
pre-registered design (a new sample split, or a genuinely out-of-sample period) to avoid look-ahead
contamination of what would become a new hypothesis's own test.
