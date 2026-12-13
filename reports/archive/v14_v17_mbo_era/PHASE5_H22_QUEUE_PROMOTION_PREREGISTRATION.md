# Phase 5 pre-registration — Idea #14 / H22, Queue-Promotion Reversion (written before running anything)

Second hypothesis test run this cycle. Motivated by `reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`'s
finding that idea #18 (flow persistence -> continuation) held on a calm day but was contradicted on the
stress day specifically at 1-5s horizons, where price reverted *harder* during persistent flow bursts.
That result flagged Group B's absorption/queue-promotion mechanism as a better fit for the stress day.
This test goes directly at that mechanism rather than re-running #18 on more days.

Tests **idea #14** (replenishment character) and **H22** (queue-promotion reversion engine) together,
since #14 operationalizes H22's mechanism: *"after a best-queue depletes and price ticks, the promoted
queue is typically large -> reversion-favoring imbalance (fade); continuation (follow) occurs only on
the 'reset' (participants accept the new price, promoted queue pulled/consumed)."*

**No conclusions from any prior session's deleted queue-promotion work are carried forward** (see project
memory) -- this is a fresh implementation and a fresh test against the current hypothesis register's
text only.

## Hypothesis, stated mathematically (Phase 5 Step 1)

- **Promotion**: any change in the best bid or best ask price (`engine/features/queue_promotion.py::
  QueuePromotionClassifier`, detected by comparing consecutive events' post-application best price).
- **Classification**: over a 2-second window after promotion, accumulate FILL volume vs. CANCEL volume
  at the exact newly-promoted (side, price), using the order's true resting location from `order_index`
  (not a mutation's own, potentially implied-matching-unreliable, `price` field). **Sticky** if FILL
  volume > CANCEL volume; **pulled** if CANCEL > FILL; **ambiguous** if neither (including zero
  activity). Ratio threshold = 1.0 (simple majority), the simplest defensible choice -- not tuned.
- **Forward response**: measured via `MarkoutTracker` at the same five standard horizons (100ms, 500ms,
  1s, 5s, 30s) used throughout this project, with a sign convention where **positive = continuation**
  (price kept moving the same direction as the promotion) and **negative = reversion** (price moved back
  toward the pre-promotion level), regardless of whether the promotion itself was up or down -- this
  makes sticky and pulled cohorts directly comparable on one sign.

## Falsifiable prediction

**H22 predicts: sticky (absorbed) promotions should show more negative (reversion) forward response than
pulled (reset) promotions, which should show more positive (continuation) response** -- i.e. the sticky
curve should sit below the pulled curve at every horizon, and ideally sticky should be negative while
pulled is positive.

**Falsification:** if sticky and pulled curves are statistically indistinguishable, or if sticky reads
*more* continuation-like than pulled (the reverse of the prediction), H22 gets no support from this test.

## What would NOT be a fair test of this, stated in advance

- Treating a result from only one day as general -- both 2020-01-02 (calm) and 2020-03-13 (stress) are
  run and reported separately, explicitly to check whether this mechanism (unlike #18 alone) explains
  the stress day specifically, which is the whole reason this test was chosen next.
- Tuning `sticky_ratio` or the classification window after seeing results and re-running until a cleaner
  split appears -- the 1.0 ratio and 2-second window are fixed before looking at any real-data output.
  Any future re-parameterization is a new, separately logged trial against the variant budget, not a
  silent adjustment to this one.
- Treating "ambiguous" promotions as a nuisance to discard -- their count and response (if any) are
  reported too, since a framework with a large ambiguous bucket is telling you the classification itself
  is under-specified, which is a finding, not noise to hide.
- Using this test's numbers to calibrate anything -- both days tested are 2020, discovery/falsification
  only (RESEARCH_RULES.md 0.20).

## Multiple-comparisons / variant-budget note

**Cumulative trial count after this test: 2 of 18** (idea #18 was trial 1; this is trial 2, testing
ideas #14/H22 together as one combined mechanism per the register's own framing that #14 *is* H22's
operationalization, not two separate trials).
