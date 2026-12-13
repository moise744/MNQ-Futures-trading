# XAU/USD Phase 5 — Hypothesis H54 Pre-Registration: 3-Way Joint GVZ + Own-Range + VIX Model

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** Completes the
volatility-forecasting thread (H50 GVZ, H51 own-range, H52 joint GVZ+own-range, H53 VIX, all ★ SUPPORTED ★) by
testing whether all three predictors remain independently significant together — directly mirroring the MNQ
track's own eventual 3-way extension (Hypothesis QQQQQQ), which found that its own third predictor's
contribution vanished in validation once the other two were present. Reached independently here, on this
track's own evidence, not assumed to replicate that specific outcome.

## 1. Novelty check (RESEARCH_RULES.md 0.22)

No prior XAU/USD hypothesis (H1-H53) has combined three predictors in one joint regression — genuinely new
statistical design for this track, reusing the already-established OLS/z-score/frozen-dev-coefficients
methodology (H52) verbatim (RESEARCH_RULES.md 0.11).

## 2. Construction

- **Predictors**: GVZ_t, gold's own range_t, and VIX_t — all z-scored using dev-block-only mean/std, frozen
  and applied unchanged to validation.
- **Target**: gold's own realized range on day *t+1*.
- **Sample**: restricted to days where ALL THREE predictors are available — the GVZ-covered period
  (2008-06-03 onward) remains the binding constraint, identical to H52's own restriction.
- **Test**: `statsmodels.api.OLS`, fit once on dev, frozen, applied to validation — identical procedure to H52.

## 3. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2008-06-03 → 2018-12-31)**: ALL THREE coefficients must be positive AND all three p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind, frozen dev coefficients)**: ALL THREE
  coefficients must be positive AND all three p < 0.05.
- Both gates required for SUPPORTED. If any one predictor's own coefficient loses significance once the other
  two are present, that is itself the answer this trial exists to find — reported honestly, not treated as a
  failure to be worked around, exactly as H52 already did for the 2-way case, and exactly as MNQ's own
  QQQQQQ did for its own 3-way case.

## 4. Self-test plan

A synthetic, genuinely sequential panel (learning directly from H52's own caught-and-fixed fixture bug — the
target series must be built forward from the prior day's own value plus that day's three predictors, never
as independently-drawn arrays patched together after the fact) with a known linear relationship, verifying
the fit recovers the correct positive sign on all three coefficients before touching real data.
