# Phase 5 pre-registration — Replication of the calm/stress regime split (written before running anything)

Session 8's significance testing found idea #18 (flow persistence) statistically real on the calm day
(2020-01-02) and inconclusive on the stress day (2020-03-13), while idea #14/H22 (queue-promotion) was
the near-mirror opposite: not established on the calm day, statistically real on the stress day. Two
days each is enough to notice a clean pattern, not enough to trust it. This test adds two more days,
one per regime type, and checks whether the same split holds.

## Day selection rule (fixed before looking at any H18/H22 results for these days, to avoid cherry-picking)

- **New "calm-type" day: 2020-06-15.** Not chosen for any volatility characteristic observed in this
  project's own H18/H22/markout work -- it is already a neutral reference point in the corpus from
  unrelated work (`reports/PHASE2_FRONT_MONTH_RESOLVER.md`: the MNQM0->MNQU0 quarterly roll date, found
  purely from volume-crossover bookkeeping months before any hypothesis test existed). Reusing an
  already-known, mechanically-selected date avoids picking a "calm" day by eye.
- **New "stress-type" day: 2020-03-20.** Within the same acute COVID-crash window as 2020-03-13 (one
  week later, still inside the March 2020 volatility event that RESEARCH_RULES.md 0.20 names explicitly as
  the corpus's stress period) -- chosen to test replication *within* the same known-volatile episode,
  not a different, unrelated volatile day, which would conflate "does this regime-type replicate" with
  "is every high-volatility day the same."
- Both are 2020, so both remain fully within the discovery/falsification-only corpus rule (RESEARCH_RULES.md
  0.20) -- no calibration claim is made from any of this.

## What is being tested

Exactly the same tooling, parameters, and pre-registered predictions as sessions 6-8, unchanged:
- Idea #18: `engine/features/flow_persistence.py::BurstConditionedResponse` vs. `PriceResponseEstimator`
  baseline. Same burst definition (10s window, participation >= 0.5, >= 20 contracts).
- Idea #14/H22: `engine/features/queue_promotion.py::QueuePromotionClassifier`. Same classification
  window (2s) and sticky ratio (1.0).
- Same significance method (`engine/features/significance.py`, block bootstrap, block_size=15,
  n_bootstrap=2000, seed=0) and same five horizons.
- Same 300,000-event replay cap per day.

## Falsifiable prediction

**If the calm/stress split found in sessions 6-8 is a real regime effect rather than a two-day
coincidence:** 2020-06-15 (calm-type) should show idea #18 significant and idea #14/H22 not significant
(matching 2020-01-02's pattern); 2020-03-20 (stress-type) should show idea #14/H22 significant and idea
#18 not significant, or at least not contradicted (matching 2020-03-13's pattern).

**Falsification:** if either new day shows the *opposite* pattern from its regime type's prediction (e.g.
2020-06-15 shows #18 non-significant, or 2020-03-20 shows #14/H22 non-significant while #18 becomes
significant), the calm/stress-conditioning story does not replicate cleanly and must be reported as such
-- a finding, not a failure to be quietly re-run with different parameters.

## What would NOT be a fair test of this, stated in advance

- Adjusting the burst/classification parameters if the new days don't replicate cleanly, then re-running
  until they do -- any such adjustment is a new, separately logged trial, not a silent fix to this one.
- Treating four days total (two per regime type) as a validated general rule even if replication holds --
  it would upgrade confidence, not settle the question.
- Cherry-picking which of the five horizons to report if results are mixed across horizons -- all five
  are reported for both mechanisms on both new days, as in every prior report this cycle.

## Multiple-comparisons / variant-budget note

This is a **replication of existing trials 1 and 2**, not a new hypothesis -- per
`reports/PHASE2_SPLIT_AND_BUDGET.md`'s own rule that parameter/day variants of an existing trial count
against that trial's internal budget for reporting purposes rather than opening new slots.
**Cumulative trial count remains 2 of 18** after this test, same as after session 8.
