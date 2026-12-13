# XAU/USD Phase 5 — Hypothesis H47: H45's Top-Quartile Threshold, Tested Fresh on the Validation Block

**Status: pre-registered, frozen before any result is computed.**

## 1. Motivation

The vol-scaling diagnostic (`XAUUSD_PHASE7_HYPOTHESIS_H43_VOL_SCALING.md`) did not resolve H43/H46's DSR
tension — if anything it made the Sharpe slightly worse (0.088→0.060), suggesting the low risk-adjusted
Sharpe is not simply an artifact of unscaled exposure on high-volatility days. One test remains that follows
the exact same non-adaptive discipline that made H46 informative: **H46 took H44's own median-magnitude
threshold (0.0200, fixed on the 2008-2018 dev block) and tested that SAME fixed number, unchanged, on the
untouched 2019-2022 validation block — it was not re-derived.** H45's own top-quartile threshold has never
received this same treatment; it was only ever evaluated on the dev block itself, where it produced the best
point estimate (r=+0.1212, clears cost) but failed DSR decisively (diagnosed as an adaptive-threshold-sequence
artifact, since it was the second escalation after H44).

This is NOT a re-run of H45's adaptive search — the search itself is over (H45 was declared, explicitly, the
last magnitude-threshold variant). This is a single, fixed, already-computed number from that already-closed
search, tested exactly once on data it has never touched — structurally identical to what H46 already did for
H44's threshold.

## 2. Construction, fixed in advance

- **Threshold**: `|breakeven_change| ≥ 0.0300` — the exact 75th-percentile value computed on the 2008-2018 dev
  block by H45's own script, re-derived by direct recomputation (not eyeballed) and carried forward unchanged.
- **Data**: the untouched 2019-2022 validation block (same block H46 used).
- **Gate 1 (primary)**: block-bootstrap correlation(breakeven_change, gold_return) on the qualifying subset,
  α=0.05, must be positive and significant.
- **Gate 2**: if Gate 1 passes, mean signed edge vs. H43's own already-computed worst-case cost (1.5855 pts).
- **DSR**: computed and reported regardless of Gate 1/2 outcome, exactly as for every other trial this session.

## 3. Decision rule

SUPPORTED only if Gate 1 passes (positive, p<0.05) AND Gate 2 clears cost. Any other outcome is NOT SUPPORTED,
reported plainly. This is explicitly the last variant on this specific magnitude-threshold line of
investigation — no further threshold value will be tried regardless of outcome, matching H45's own
already-stated commitment.

## 4. Variant budget

XAU/USD trial 48 of 50 (2 remaining after this trial).
