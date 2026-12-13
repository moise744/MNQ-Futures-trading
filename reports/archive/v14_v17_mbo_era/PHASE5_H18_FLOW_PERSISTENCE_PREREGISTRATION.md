# Phase 5 pre-registration — Idea #18, Signed-Flow Persistence (written before running anything)

This is the first hypothesis test run under this v14.0 cycle. It was not picked arbitrarily: it follows
directly from `reports/PHASE3_REGIME_AGREEMENT.md`'s finding that η (flow-sign persistence) and
R(h)/VR (price persistence) disagree, and from `reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`
independently motivating "does persistent flow actually drive price, or get absorbed" as an open
question. It directly tests **idea #18** from the hypothesis register (Group C, "the continuation
engine"): *"persistent one-sided participation is the footprint of an ongoing metaorder; price continues
while it persists (follow) and reverts once it stops (fade)."*

Written and committed **before inspecting any 2020-03-13 or 2020-01-02 burst-conditioned results** --
only the already-published unconditional R(h)/η/VR numbers from prior reports have been seen.

## Hypothesis, stated mathematically (Phase 5 Step 1)

- **Setup:** at every canonical event, maintain `RollingSignedFlow` (already built, `engine/features/
  order_flow.py`) over a trailing time window on the dominant outright. Define a **burst** as any TRADE
  event where the rolling `participation_rate` has absolute value >= 0.5 (net flow at least 50%
  one-directional in the window) and the window is warm (has accumulated >= 1 full window of history) and
  has a minimum trailing volume (avoids flagging on near-empty windows).
- **Conditional response:** for every burst-qualifying trade, record its price and the *burst's* direction
  (sign of `participation_rate`, not necessarily this individual trade's own aggressor sign) into a
  markout-style forward tracker (reusing `engine.features.markout.MarkoutTracker`'s forward-only horizon
  resolution machinery), at the same horizons already used elsewhere in this project (100ms, 500ms, 1s,
  5s, 30s).
- **Baseline:** the already-published *unconditional* R(h) curve for the same day/window
  (`reports/PHASE3_REGIME_AGREEMENT.md`), which treats every trade equally regardless of surrounding flow
  state.

## Falsifiable prediction (Phase 1's "predict before you confirm")

If idea #18 is real, **the burst-conditioned response curve should be *more* persistent (flatter, less
prone to decaying toward/through zero, or more positive at long horizons) than the unconditional
baseline** -- burst moments are exactly when a metaorder is plausibly mid-execution, so price should be
more likely to keep moving in that direction than a randomly chosen trade would.

**Falsification:** if the burst-conditioned curve decays *at least as much* as the unconditional
baseline (i.e., conditioning on high flow-persistence buys no additional persistence in price), idea #18
gets no support from this test. If it decays *more* or reverses *harder* than baseline, that would be a
genuinely surprising, notable finding worth flagging prominently (a stronger fade signature exactly when
follow was predicted) -- also a legitimate, reportable outcome, not something to bury.

## What would NOT be a fair test of this, stated in advance

- Testing only on 2020-03-13 (the stress day already known to show reversion in the unconditional R(h))
  and treating a "burst decays too" result as confirming H18 is false generally -- 2020 is
  discovery-only (RESEARCH_RULES.md 0.20) and a single stress day cannot settle anything; both 2020-01-02 (calm)
  and 2020-03-13 (stress) are run, and results are reported per-day, not pooled into one number that
  could hide a regime-dependent effect.
- Treating any resulting numbers as calibrated thresholds -- this is existence/falsification work on
  2020 data only, per RESEARCH_RULES.md 0.20's corpus discipline. No number from this test may be used to size,
  threshold, or calibrate anything for 2026 trading.
- Cherry-picking the horizon that looks best -- all five horizons are reported for both conditions.

## Multiple-comparisons / variant-budget note

This is one hypothesis test (idea #18) against the pre-declared 18-slot variant budget
(`reports/PHASE2_SPLIT_AND_BUDGET.md`) -- **cumulative trial count after this test: 1 of 18.** This is a
2020-only existence/falsification pass; it does not consume any of the 2026 development-block budget for
calibration purposes, since no calibration is being attempted.
