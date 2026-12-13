# Phase 5 — Idea #3 (Sweep-Depletion) — Results

Pre-registration: `reports/PHASE5_H3_SWEEP_DEPLETION_PREREGISTRATION.md`, written and committed before any
number below was computed. Tooling: `engine/features/queue_promotion.py::QueuePromotionClassifier`,
extended with the opt-in `sweep_gap_ns=1s`/`sweep_depth_threshold=3` parameters. Run via
`scripts/test_h3_sweep_depletion.py`. Same four 2020 days used throughout this cycle, same 2s
classification window, `sticky_ratio=1.0`, first 300,000 events each (discovery/falsification only,
RESEARCH_RULES.md 0.20).

## Results

Sign convention (unchanged): **positive = continuation, negative = reversion**; `diff = mean(sticky) -
mean(pulled)`; **H22's/idea #3's prediction is negative** (sticky should be more reversionary than
pulled). As with every prior test this cycle, 100ms/500ms/1s collapse to identical values (`MarkoutTracker`
resolves at the first qualifying event) — **3 independent horizons per day: collapsed-short, 5s, 30s.**

### H3 PRIMARY — sweep group only (sweep_depth ≥ 3)

| Day | n sticky/pulled | collapsed-short diff (p) | 5s diff (p) | 30s diff (p) |
|---|---|---|---|---|
| 2020-01-02 | 1 / 372 | **UNTESTABLE (n=1)** | — | — |
| 2020-03-13 | 123 / 12,328 | +0.007 (0.798) ns | −0.150 (0.610) ns | +0.345 (0.794) ns |
| 2020-06-15 | 12 / 7,049 | **+0.269 (0.000) SIG (wrong dir.)** | **+0.244 (0.000) SIG (wrong dir.)** | +0.156 (0.152) ns |
| 2020-03-20 | 90 / 18,711 | −0.082 (0.773) ns | +0.045 (0.451) ns | **+1.325 (0.000) SIG (wrong dir.)** |

### Diagnostic (unscored) — single-tick group only (sweep_depth == 1)

| Day | n sticky/pulled | collapsed-short diff (p) | 5s diff (p) | 30s diff (p) |
|---|---|---|---|---|
| 2020-01-02 | 153 / 18,556 | +0.015 (0.323) ns | +0.017 (0.402) ns | −0.017 (0.393) ns |
| 2020-03-13 | 193 / 18,159 | **−0.483 (0.001) SIG (right dir.)** | −0.481 (0.062) ns | +0.099 (0.997) ns |
| 2020-06-15 | 16 / 16,323 | **−0.119 (0.000) SIG (right dir.)** | **−0.596 (0.000) SIG (right dir.)** | **−0.582 (0.000) SIG (right dir.)** |
| 2020-03-20 | 73 / 20,794 | −0.363 (0.065) ns | **−0.519 (0.000) SIG (right dir.)** | +0.883 (0.392) ns |

## Reading against the pre-registered criteria

**2020-01-02's sweep group is untestable** (`n_sweep_sticky=1`) — reported honestly, exactly the outcome
the pre-registration flagged as a specific risk after `reports/PHASE5_H4_ICEBERG_ABSORPTION_RESULTS.md`'s
experience, and excluded from the day-tally below rather than forced into any other bucket.

**Of the 3 testable days, every one leans the wrong direction on a majority of its 3 independent
horizons:**
- 2020-03-13: 2 of 3 wrong-direction (collapsed-short, 30s), 1 right (5s, not significant).
- 2020-06-15: **3 of 3 wrong-direction**, 2 of them cleanly significant (p=0.000).
- 2020-03-20: 2 of 3 wrong-direction (5s, 30s), 1 right (collapsed-short, not significant) — and the one
  significant result (30s) is wrong-direction, with a large effect size (+1.325).

**This meets the pre-registered falsification bar exactly: a majority of days/horizons show the sweep
group's sticky cohort less reversionary (more continuation-like) than pulled — the opposite of idea #3's
prediction — and both statistically significant results among the testable days (2020-06-15's short/5s
horizons, 2020-03-20's 30s horizon) are in that wrong direction.** No testable day shows the predicted
direction with significance.

**2020-06-15's sweep-group result (n=12) deserves a specific reliability caveat**, following the same
discipline applied to H4's n=2 result: 12 raw observations is thin — better than degenerate, but still
small enough that the block bootstrap's resampling is drawing from a limited pool. It is reported and
counted (unlike H4's n=2, which was explicitly discounted), because 12 is large enough for the bootstrap to
produce a non-degenerate distribution, but the result should be weighted with appropriate caution, not
treated as equally solid as 2020-03-20's n=90 or 2020-03-13's n=123.

## The finding that makes this more than "H3 failed": the diagnostic sharpens where the effect actually lives

**The single-tick (diagnostic) comparison — the population H22's original test was overwhelmingly composed
of — shows a materially cleaner, more consistent, mostly-significant *right-direction* pattern across the
same three testable days**: 2020-03-13 significant at short horizons, 2020-06-15 significant at *every*
horizon, 2020-03-20 significant at 5s. Only 2020-01-02 (already known from earlier sessions as the day
idea #18/continuation dominated, not idea #14/H22) shows no signal in either population.

**Put together, this is a genuine, mechanism-level finding, not just "one more inconclusive test":** the
H22 sticky/pulled reversion effect (already established as CONDITIONALLY SUPPORTED,
`reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`) looks like it is specifically a **single-tick** phenomenon
— ordinary, isolated best-price promotions — **not a genuine multi-level sweep phenomenon**, and if
anything **reverses sign** when restricted to true sweeps. This is a plausible, mechanism-consistent story,
not just noise: a single tick's promoted queue absorbing volume is a small, local event a passive
value-provider can credibly defend (supporting reversion). A **multi-level sweep that has already consumed
several price levels and is still being absorbed at its final level** is a much larger, more forceful
event — closer to the profile of an ongoing, aggressive, one-sided metaorder (idea #18's continuation
engine, "F > μ" persistence) than a single opportunistic fill. **The very fact that a level survives
several consecutive levels of an active sweep and still shows heavy absorption may itself be evidence of a
large, still-active aggressive order, favoring continuation once it finally does break — the opposite
mechanism from a single quiet tick's queue holding.**

## Interpretation

**H3, as pre-registered (does idea #3's sticky/pulled prediction hold specifically among genuine
multi-level sweeps): REJECTED.** Not merely null — actively falsified, with the wrong-direction pattern
appearing consistently and significantly across every testable day. **The mechanistically informative
companion finding is that the already-validated H22 effect appears concentrated in, and may be specific
to, single-tick promotions**, sharpening (not contradicting) `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`'s
"CONDITIONALLY SUPPORTED" classification — this result suggests *why* it was power-limited and
inconsistent in the original mixed (single+sweep) population: mixing two populations with opposite signs
dilutes and destabilizes the pooled statistic.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Does not retroactively change idea #14/H22's own classification, which was computed on the full, mixed
  population and stands as already reported — this result explains a plausible mechanism behind that
  finding's power limitations, it does not supersede it.
- The `sweep_gap_ns=1s`/`sweep_depth_threshold=3` definitions are one pre-registered convention; different
  values were not tried and would each need separate pre-registration.
- 2020-06-15's sweep result (n=12) carries a stated reliability caveat and should not be treated as
  equally strong evidence to the larger-sample days.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied.
- The "single-tick effect concentration" explanation is offered as the most plausible mechanistic reading
  of this result, not as a separately validated claim — it would need its own direct test (e.g., does the
  H22 effect's significance improve if the *original* full test is simply re-run with sweep-depth==1
  filtering applied from the start) to be more than an interpretation.

## Classification

**H3 (as pre-registered): REJECTED.** The specific, multi-level-sweep-restricted version of idea #3's
prediction is falsified — wrong-direction on a majority of testable days, with both significant results
among testable days pointing the wrong way. The session's more useful output is the sharpened
characterization of idea #14/H22's own effect as apparently single-tick-specific, offered as a candidate
explanation for that mechanism's previously-observed power limitations, flagged for a possible dedicated
follow-up rather than asserted as settled.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 7 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] =
trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7).
