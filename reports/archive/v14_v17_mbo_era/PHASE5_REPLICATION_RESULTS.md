# Phase 5 — Replication Results: the Calm/Stress Regime Split Does NOT Replicate

Pre-registration: `reports/PHASE5_REPLICATION_PREREGISTRATION.md` (day selection and predictions fixed
before running). Tooling unchanged from sessions 6-8 (`engine/features/flow_persistence.py`,
`engine/features/queue_promotion.py`, `engine/features/significance.py`), run via
`scripts/test_replication.py`, which calls the exact same `run()` functions as the original tests.
**2020 data only** (discovery/falsification, RESEARCH_RULES.md 0.20).

## Headline finding, stated plainly

**The clean "idea #18 owns the calm regime, idea #14/H22 owns the stress regime" story from
`reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md` / `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`
does NOT replicate on two additional days.** Neither new day reproduces the pattern its regime label
predicted. This is reported as a real finding, not smoothed over -- exactly the falsification-first
outcome RESEARCH_RULES.md asks this project to prioritize over confirmation.

## Full results, all four days now tested, idea #18 (predicts positive diff = continuation)

| Day | Label | 100ms | 500ms | 1s | 5s | 30s |
|---|---|---|---|---|---|---|
| 2020-01-02 | orig. calm | +0.045 **sig** | +0.032 ns | +0.055 **sig** | +0.135 **sig** | +0.196 **sig** |
| 2020-03-13 | orig. stress | +0.079 ns | +0.004 ns | -0.071 ns | -0.199 ns | +0.308 ns |
| 2020-06-15 | new "calm" | +0.032 ns | +0.085 ns | +0.071 ns | **-0.632 sig (opposite sign)** | -1.385 ns |
| 2020-03-20 | new "stress" | -0.073 ns | -0.046 ns | -0.175 ns | **-0.754 sig (opposite sign)** | -1.037 ns |

(values are the block-bootstrap point estimate of conditional-minus-unconditional response; "sig" =
p<0.05; "opposite sign" flags a significant result in the direction opposite idea #18's prediction.)

**Reading across all four days:** only the original calm day (2020-01-02) shows clean, multi-horizon
significant support for idea #18. One day (2020-03-13) is neutral. **Two of four days
(2020-06-15 and 2020-03-20) show a *significant* result at 5s in the opposite direction** -- burst
periods showing *more* reversion, not more continuation, than the unconditional baseline. Neither of
those two contradicting days is the one their regime label ("calm") would have predicted to fail, and
one of them is literally the day this project's own selection rule called "calm-type." **The regime
label does not track which days support or contradict idea #18; day-to-day variation does.**

## Full results, all four days now tested, idea #14/H22 (predicts sticky < pulled, i.e. negative diff)

| Day | Label | 100ms | 500ms | 1s | 5s | 30s |
|---|---|---|---|---|---|---|
| 2020-01-02 | orig. calm | -0.001 ns | -0.001 ns | -0.001 ns | -0.001 ns | -0.029 ns |
| 2020-03-13 | orig. stress | -0.446 **sig** | -0.446 **sig** | -0.446 **sig** | -0.469 **sig** | +0.025 ns (fails) |
| 2020-06-15 | new "calm" | +0.002 ns (fails) | +0.002 ns (fails) | +0.002 ns (fails) | **-0.269 sig** | -0.259 ns |
| 2020-03-20 | new "stress" | -0.224 ns | -0.224 ns | -0.224 ns | -0.286 ns | +0.769 ns (fails) |

**Reading across all four days:** direction is consistent with the prediction in 15 of 20 day-horizon
cells (75%), and **every single significant result across all four days is in the predicted direction**
-- no day-horizon combination significantly contradicts H22. But **which days reach significance does
not track the calm/stress label either**: the original stress day is the strongest (4 of 5 horizons
significant), the *new* "calm" day is significant at one horizon (5s) where the *original* calm day
was not significant anywhere, and the new "stress" day -- which the regime label predicted would
replicate the original stress day's strength -- reaches significance nowhere.

## Interpretation

**Two different, honest conclusions for the two mechanisms, not one shared verdict:**

1. **Idea #18 (flow persistence -> continuation) is weakened by this replication, not merely
   "regime-dependent."** It has one day of clean significant support, one neutral day, and **two days
   with a significant result in the opposite (reversion) direction at the 5s horizon specifically**.
   Significant evidence *against* a hypothesis on half the days tested is a materially different, more
   serious finding than "inconclusive on some days." The original calm-day validation looks, in
   hindsight, more consistent with being the atypical day of the four than the representative one.
2. **Idea #14/H22 (queue-promotion absorption -> reversion) survives this replication in a weaker but
   still-real form.** No day-horizon cell significantly contradicts it anywhere across all four days,
   and the direction is consistent 75% of the time. What does NOT survive is the *specific claim that
   calm-vs-stress explains when it fires* -- statistical power (which day happens to produce a large
   enough, low-enough-variance sticky cohort) looks like it explains the pattern of significance at
   least as well as market regime does. This is closer to "a real, recurring, but not-yet-well-power-ed
   mechanism" than "a regime-conditional one."

**The calm/stress regime-conditioning framing itself should be retired for both mechanisms** until a
better regime proxy than "a roll date" / "same crash week" is found and tested -- RESEARCH_RULES.md's own
unresolved question of how to combine the four disagreeing Section 2 regime estimators
(`reports/PHASE3_REGIME_AGREEMENT.md`) remains exactly as unresolved as before, and this replication is
a data point that a naive calendar-based regime label is not a adequate substitute for it.

## Classification updates (superseding prior reports' framing, cross-referenced there)

- **Idea #18: downgrade from "VALIDATED (calm) / INCONCLUSIVE (stress)" to WEAK / MOSTLY REJECTED at
  the 5s horizon specifically**, where two of four days now show significant evidence against it,
  versus one day of support. At shorter horizons (100ms-1s) the picture remains genuinely inconclusive
  (mostly non-significant in either direction across days). **Not rejected outright** -- one day's clean
  multi-horizon confirmation is real data too -- but no longer a validated finding on any identified
  regime.
- **Idea #14/H22: retains CONDITIONALLY SUPPORTED status, with the "stress regime" qualifier removed.**
  Restate as: real, directionally consistent (never significantly contradicted) but power-limited by a
  small, sample-hungry "sticky" cohort (43-424 observations across the four days tested) -- statistical
  power, not identified market regime, appears to be the operative constraint on when it reaches
  significance.
- `reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md` and `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`
  retain their original per-day numbers (those are correct, unchanged records of what those two days
  showed) but their **Classification sections' regime-conditional framing is superseded by this
  document** and should be read together with it, not in isolation.

## What this does NOT establish

- Still 2020-only (RESEARCH_RULES.md 0.20); four days is more evidence than two but still not enough to
  calibrate anything, and this remains existence/falsification work.
- The small sticky-cohort sample sizes (43 on 2020-06-15) mean H22's non-significant cells are
  underpowered, not necessarily null -- absence of significance is not evidence of absence here, stated
  explicitly rather than conflated.
- No attempt has been made yet to find a *better* regime proxy (e.g. realized volatility computed
  directly, rather than a calendar-based label) that might still explain the day-to-day pattern seen
  here -- this replication rules out the specific "calm calendar day vs. crash-week calendar day" proxy,
  not the general idea that *some* regime conditioning could still explain the pattern.

## Multiple-comparisons / variant-budget note

Per the pre-registration, this is a replication of existing trials 1 and 2, not new trials.
**Cumulative trial count remains 2 of 18.**
