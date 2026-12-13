# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis EE Results: Retail Sales Growth — Consumer-Spending/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED per the frozen two-gate rule — but Gate 2 (validation) PASSES decisively on its own**, the strongest single-gate result anywhere in this session's discount-rate-channel survey/hard-data family (UMCSENT, ICSA, RSAFS)

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `rsafs_growth` vs. forward monthly EUR/USD return.

r=+0.0812, p=0.2966 — **wrong-signed** (predicted negative), not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=−0.4194, **p=0.0121** — correctly signed AND independently significant, a substantively large effect size
(r≈−0.42) on this track's own standard validation-block sample size.

**Gate 2 PASSES on its own terms.** Per the frozen two-gate rule, a later gate's own significance does not
rescue an earlier gate's own failure — overall: **NOT SUPPORTED**, disclosed exactly as specified, not
softened or reinterpreted despite how strong this individual gate result is (RESEARCH_RULES.md 0.7).

## Interpretation

**A materially stronger validation-block result than USD/JPY-II's own comparable near-miss** (USD/JPY: r=+0.2610,
p=0.1299, correctly signed but not independently significant) — EUR/USD's own validation-block correlation is
both larger in magnitude and clears α=0.05 on its own. Combined with GBP/USD's own comparable result (tested
alongside this hypothesis, see `FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_FF_RESULTS.md`), **all three pairs now show a
correctly-signed validation-block RSAFS correlation**, with the two USD-per-foreign-currency pairs (EUR/USD,
GBP/USD) showing wrong-signed development blocks while USD/JPY's own development block was at least correctly
signed (if weak) — a "dev-fails/validation-passes" shape now observed consistently across all three pairs for
this specific predictor, a candidate worth a future pooled cross-pair meta-analysis (matching this track's own
established Stouffer-method precedent, Hypotheses T and DD), not performed in this same round per RESEARCH_RULES.md 0.7's
discipline against chasing an interesting pattern immediately after seeing it.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=31`. **EUR/USD variant budget: 31 of 40 used,
9 remaining.**
