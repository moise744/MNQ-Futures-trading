# XAU/USD Phase 5 — Hypothesis H52 Pre-Registration: Joint GVZ + Gold's Own Trailing Range Model

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** Directly motivated by H51's
own explicitly-named open question: are H50 (GVZ) and H51 (gold's own trailing range) genuinely independent
predictors of forward range, or does one substantially subsume the other? Mirrors the MNQ track's own
AAAAA→BBBBB joint-regression precedent exactly.

## 1. Novelty check (RESEARCH_RULES.md 0.22)

No prior XAU/USD hypothesis (H1-H51) combines two predictors in a joint regression for a magnitude/range
target — genuinely new statistical design for this track, though the *tool* (OLS with z-scored predictors,
fit on dev, applied frozen to validation) is reused verbatim from the MNQ track's own already-established
H_BBBBB/H_OOOOOO methodology (RESEARCH_RULES.md 0.11).

## 2. Construction

- **Predictors**: GVZ's close on day *t* (z-scored using dev-block-only mean/std, frozen and applied
  unchanged to validation) and gold's own realized range on day *t* (z-scored the same way).
- **Target**: gold's own realized range on day *t+1*.
- **Sample**: restricted to days where BOTH predictors are available — i.e., the GVZ-covered period
  (2008-06-03 onward), since GVZ is the binding data-availability constraint (matching H50's own already-
  disclosed restriction, not a new one).
- **Test**: `statsmodels.api.OLS`, fit once on the dev block, coefficients frozen and applied to validation
  without refitting — the identical procedure already used for H_BBBBB/H_OOOOOO/H_QQQQQQ on the MNQ track.

## 3. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2008-06-03 → 2018-12-31)**: BOTH coefficients must be positive AND both p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind, frozen dev coefficients)**: BOTH
  coefficients must be positive AND both p < 0.05.
- Both gates required for SUPPORTED. If either predictor's own coefficient loses significance once the other
  is present, that is itself the answer to H51's own open question — reported honestly either way, not
  treated as a failure to be worked around.

## 4. Self-test plan

A synthetic panel where the target is a known linear combination of both z-scored predictors plus noise,
verifying the fitted coefficients recover the correct signs and the join is date-aligned correctly (no row
uses a GVZ or range value paired with the wrong target date).
