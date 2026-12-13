# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis W Results: US 10Y-2Y Treasury Yield Curve Slope

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_W_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block correctly signed but weak, validation independently significant; the FOURTH USD/JPY hypothesis now showing this exact recurring pattern

## Gate 1 — Development block (2008-2021)

n=3,487. Primary 1-day horizon: **r=+0.0187, p=0.3996** — correctly signed (predicted positive) but weak, not
close to significance. Secondary horizons (5d, 10d) show no meaningful signal, both wrong-signed and far from
significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=748. Primary 1-day horizon: **r=+0.0798, p=0.0448** — correctly signed and **independently significant** on
its own terms, clearing α=0.05. Secondary horizons (5d, 10d) are also correctly signed but not significant.

**Gate 2 technically PASSES on its own**, but per the pre-registered decision rule, **both gates are required —
Gate 1's own failure makes the overall result NOT SUPPORTED**, not decisive, exactly as this track's own
established discipline requires (RESEARCH_RULES.md 0.7 — a later gate passing does not retroactively rescue an earlier
gate's failure).

## Interpretation

**This is now the FOURTH USD/JPY hypothesis in this track to show the identical "dev-fails/validation-passes"
pattern** — after Hypotheses A (10yr yield level, p=0.9648 dev / p=0.0252 validation), D (WTI oil, p=0.0776
dev-near-miss / p=0.0008 validation), and E (April seasonality, p=0.5188 dev / p=0.0080 validation, on a
small 3-Aprils sample). This track's own already-completed budget-free regime-characterization diagnostic
(`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) independently confirmed 2022-2024 as a genuine
statistical outlier specifically in USD/JPY's own price-return history (93rd percentile trend magnitude, 88th
percentile volatility, among 217 overlapping 3-year windows spanning 2008-2024) — a period this statistically
extreme is exactly the kind where many unrelated predictors can appear to "work" purely by coincidentally
correlating with the dominant trend, without carrying genuine regime-general predictive content.

**This fourth instance is genuinely informative in a specific way**: the yield-curve-*slope* predictor tested
here is constructed from the same two underlying series (DGS10, DGS2) already tested individually as
Hypotheses A and B — A showed this exact dev-fail/validation-pass pattern, while B (the 2-year level alone)
showed a clean null on both gates with no such pattern. The slope's own validation-block significance is
therefore not entirely surprising given it shares A's own DGS10 component — but the *slope*, as its own
distinct predictor, adds no new information beyond what A's own already-flagged 2022-2024-concentrated pattern
already showed; if anything, this reinforces (not independently confirms) that whatever produces A's own
validation-block signal is concentrated in the DGS10 component specifically, since B (DGS2) never showed a
comparable pattern.

**Per RESEARCH_RULES.md 0.7's discipline against re-specifying after seeing a result, no follow-up (e.g., a
DGS10-only comparison against this slope construction, or a CPCV robustness check matching the one already run
for Hypotheses A/D) is performed within this same round** — a budget-free diagnostic matching the
already-established precedent (`FXGOLD_USDJPY_PHASE10_HYPOTHESIS_AD_CPCV_VALIDATION_BLOCK.md`) is named as a
legitimate future step if this specific result is ever revisited.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=23`. **USD/JPY variant budget: 23 of 40 used, 17
remaining.**
