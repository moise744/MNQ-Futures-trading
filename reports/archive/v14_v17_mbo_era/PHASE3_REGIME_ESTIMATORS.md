# Phase 3 — Group A Master-Switch Regime Estimators

Implements all 4 convergent regime estimators the hypothesis register (`books/market microstructure in
practice second edition/MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_FINAL.md`, Section 2) names as
governing every other idea in the register: **"Read Section 2 first. If the regime switch (Idea #13)
cannot be estimated with useful lead time, the conditional structure of everything else weakens."**

| Estimator | Module | Status |
|---|---|---|
| R(h) propagator decay (#19) | `engine/features/regime.py::PriceResponseEstimator` | Built, tested |
| η continuation-ratio | `engine/features/regime.py::ContinuationRatioEstimator` | Built, tested |
| Variance ratio VR(k) | `engine/features/regime.py::VarianceRatioEstimator` | Built, tested |
| Kyle's λ | `engine/features/regime.py::KyleLambdaEstimator` | Built, tested (added later in the same session) |

All four of the hypothesis register's named regime estimators are now implemented.

## Design notes

- **R(h) is implemented as a specialization of the post-fill markout tracker** (`engine.features.
  markout.MarkoutTracker`), not a separate implementation: R(h) is "the average signed price move at
  horizon h after a trade," measured from the *aggressor's* side, on *every* market trade rather than a
  hypothetical passive fill of our own. That is exactly a markout computation with a different choice of
  whose fill is being measured, so `PriceResponseEstimator` composes `MarkoutTracker` rather than
  duplicating its forward-only horizon-resolution logic -- one shared piece of machinery, two research
  uses, consistent with RESEARCH_RULES.md 0.13's one-feature-library rule.
- **All three estimators sample in trade-time ("one period" = one trade), not wall-clock bars.** RESEARCH_RULES.md's
  system is explicitly event-driven with no timeframe; trade-time sampling gives a well-defined "1-period
  return" for the variance ratio and a directly comparable unit across all three estimators (R(h)'s
  trade-driven fills, η's trade-to-trade sign sequence, VR's trade-to-trade price series), which matters
  because the hypothesis register explicitly asks that the estimators be triangulated against each other
  ("they should agree if the framework is right -- that agreement is itself a built-in consistency
  test").
- **Aggressor-side convention reused, not re-derived**: `engine.features.order_flow.aggressor_side`
  (built and validated in the previous session against a concrete traced example from the owned corpus)
  is the single source of truth for "which side crossed the market" used by both `PriceResponseEstimator`
  and `ContinuationRatioEstimator`.
- **Forward-only by construction** (RESEARCH_RULES.md 0.13/0.18): none of the three estimators inspect state
  beyond the current replay position at the moment any value is produced. R(h) inherits this from
  `MarkoutTracker`; η and VR are simple rolling windows over already-observed trades.

## Testing

`tests/test_regime.py` has 11 tests: 8 for R(h)/η/VR, plus 3 for Kyle's λ (including an exact-value
regression test -- trades constructed so price_change = 3.0 * signed_size with zero noise, asserting the
recovered OLS slope equals 3.0 to floating-point precision). Coverage elsewhere includes exact-value
regression tests where the arithmetic is fully hand-derivable (e.g. an oscillating 0/1 price series must
give VR(2) == 0.0 exactly -- every 2-period return returns to the same price), not just directional
sanity checks, plus directional tests for the harder-to-hand-compute cases (blocked-persistence
increments must give VR > 1.0). **50 tests passing project-wide** after this addition (up from 39 at the
start of this batch of work).

`KyleLambdaEstimator` deliberately does **not** attempt a fade/follow classification the way
`scripts/check_regime_agreement.py` does for the other three -- λ has no universal reference point
(unlike η's 0.5 or VR's 1.0), so "high" or "low" can only be judged against MNQ's own empirically
observed distribution, which is a calibration step for later, not something to invent an arbitrary
threshold for now.

## What this report covers, and what doesn't belong here

This report is the estimator infrastructure only. **See `reports/PHASE3_REGIME_AGREEMENT.md` for the
actual real-data results** -- R(h), η, and VR were run together over real corpus days (Kyle's λ is built
but not yet included in that check, since it has no fade/follow threshold to compare against). The
headline finding there: **the three directional estimators DISAGREE with each other on every day tested
so far**, which is itself a real, reportable finding (a red flag on the "should agree" framework claim,
per the hypothesis register's own words), not a bug to be explained away or a reason to keep the
estimators here unresolved.
