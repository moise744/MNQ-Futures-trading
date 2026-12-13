# Phase 5 pre-registration — Idea #7, Round-Number Battleground (written before running anything)

Third hypothesis test this cycle, and the first genuinely new one since idea #18 and idea #14/H22
(session 10's own recommendation: after two Group A/B tests without a strategy-ready result, test a
not-yet-examined CORE idea from the register rather than continuing to chase a regime proxy for the
first two). Tests **idea #7** (Group B, "round-number battleground"): *"pre-known levels (round numbers,
prior highs/lows) where a long FIFO queue forms and physically must be consumed before price can move a
tick... levels defended by a large verified queue resist (reversion at the level); resistance fails only
when queue is fully consumed/reset."*

**Deliberately built as a thin extension of already-validated infrastructure**, not a new mechanism from
scratch: `engine/features/queue_promotion.py::QueuePromotionClassifier` already detects promotions,
records each promoted level's `initial_size`, and classifies it sticky/pulled/ambiguous via real
fill-vs-cancel volume -- exactly the "verified queue" mechanism idea #7 and idea #11 (verified-stickiness)
both describe. What's new here is only the round-number tag and the round-vs-non-round comparison; the
promotion detection and classification machinery is reused unchanged.

## Definitions, fixed before looking at any data

- **Round number**: a price that is an exact multiple of **10.0 index points** (`price % 10.0 == 0`,
  within float tolerance). Chosen because it is a simple, mechanical, pre-registered convention for a
  psychologically salient level on an index-like instrument, not tuned to this corpus. Alternative
  increments (25, 50, 100 points) are not tested here to avoid multiple-comparisons fishing across
  round-number definitions -- if this one shows nothing, a different increment is a separate,
  independently logged trial, not a silent retry.
- **Verified queue**: unchanged from idea #14/H22's operationalization -- FILL volume > CANCEL volume at
  the promoted level within a 2-second window (sticky_ratio=1.0, classification_window_ns=2s, identical
  parameters to the existing H22 test for direct comparability).
- **Same five days** used throughout this cycle: 2020-01-02, 2020-03-13 (original two), 2020-06-15,
  2020-03-20 (replication days) -- all 2020, discovery/falsification only (RESEARCH_RULES.md 0.20).

## Hypotheses, stated mathematically (Phase 5 Step 1)

1. **H7a (queue formation):** round-number promotions have a larger `initial_size` (resting queue size at
   the instant of promotion) than non-round promotions.
2. **H7b (verified defense):** round-number promotions are classified "sticky" at a higher rate than
   non-round promotions (a round level is more likely to be genuinely defended, not just quoted).

## Falsifiable predictions

**If idea #7 is real:** H7a's mean-size difference (round minus non-round) should be positive and
statistically significant; H7b's sticky-rate difference (round minus non-round) should be positive and
statistically significant. Both tested via the existing block-bootstrap machinery
(`engine/features/significance.py`) -- H7a on the raw `initial_size` values in time order, H7b by
representing "classified sticky" as a 1.0/0.0 indicator per promotion and bootstrapping the difference
in means (equivalent to a proportion-difference test).

**Falsification:** if either difference is not significant, or is significantly negative (round numbers
show *smaller* queues or *lower* stickiness than other levels), idea #7 gets no support from that
sub-test. Each of H7a/H7b is reported and judged independently -- one succeeding and the other failing is
a real, reportable partial result, not something to average into a single verdict.

## What would NOT be a fair test of this, stated in advance

- Trying multiple round-number increments (10, 25, 50, 100) and reporting only the one that shows an
  effect -- 10.0 points is the one pre-registered increment; anything else is a new, separately logged
  trial.
- Adjusting the sticky classification window or ratio to manufacture a cleaner split -- both are
  inherited unchanged from the already-settled idea #14/H22 test for comparability, not re-tuned here.
- Pooling all five days into one number without also reporting them per-day -- given this cycle's own
  recent lesson (`reports/PHASE5_REPLICATION_RESULTS.md`) that day-to-day variation can dominate a
  regime story, per-day results are reported alongside any pooled figure, not instead of it.

## Multiple-comparisons / variant-budget note

This is a genuinely new hypothesis (idea #7 has not been tested before this cycle).
**Cumulative trial count after this test: 3 of 18** (`reports/PHASE2_SPLIT_AND_BUDGET.md`).
