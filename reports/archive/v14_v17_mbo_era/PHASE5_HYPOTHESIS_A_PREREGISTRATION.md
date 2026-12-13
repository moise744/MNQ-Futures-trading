# Phase 5 — Hypothesis A Pre-Registration: Range Expansion vs. Contraction as a Breakout Precondition

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Everything in this document is fixed before
`scripts/phase5_hypothesis_a_test.py` is written or run. Per RESEARCH_RULES.md §0.5/§0.7, none of the definitions,
thresholds, or decision rules below may be changed after seeing results — a change at that point would
require a new, separately-logged trial, not a retroactive edit to this document.

## 1. Origin and mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Source: `PHASE1_ENTRYEXIT_NOTES.md` Entries #8 and #41 (Kevin Davey, rank 6 — hypothesis generator only, per
RESEARCH_RULES.md §0.12; the book itself is not evidence, only the origin of the question). The catalog is
internally inconsistent: Entry #8 requires range **expansion** (yesterday's range exceeds the range two days
prior) as a favorable precondition for a breakout entry; Entry #41 requires the opposite, range
**contraction**, for the same purpose. Neither is reconciled by the source. Two distinct, falsifiable,
mutually exclusive mechanisms are tested head-to-head:

- **H_expansion**: genuine new information is still being absorbed after a period of expanding range; market
  participants who react slowly to that information (the named loser — anchored/underreacting participants)
  continue to be wrong after a confirming breakout, producing continuation.
- **H_contraction**: a period of range contraction reflects a volatility-compression ("coiled spring")
  setup; participants positioned for continued low volatility (the named loser — short-volatility/
  complacent positioning) are forced to unwind once volatility actually expands via the breakout.
- **H_baseline (control, not itself a candidate for adoption)**: a plain N-day breakout with no range
  condition at all has no named loser of its own — exactly the "indicator crossed a threshold" pattern
  §0.6 warns against. Included only as a comparison arm: a filter is only worth adopting if it beats this,
  not merely if it shows a positive number in isolation.

## 2. Signal definition (fixed, not tuned)

- **Data**: front-month continuous OHLCV, roll-adjusted, resampled to **daily bars** from the 1-minute
  corpus via `engine.corpus.load_continuous_front_month`. Daily resolution is chosen because it is the
  literal granularity Entries #8/#41 themselves use ("yesterday's range," "two days ago") — testing at the
  source's own native resolution first, before considering an intraday adaptation, is the simpler, less
  speculative starting point (RESEARCH_RULES.md §0.3's "simplest sufficient" principle applied to bar frequency,
  not just dataset choice).
- **Breakout signal**: N=20 trading days (a standard, round, non-fitted choice — roughly one trading month;
  not selected by testing multiple values and picking the best, which would itself be an unlogged variant).
  Long signal on day *t* if close(*t*) > max(close(*t-N*)...close(*t-1*)); short signal if close(*t*) <
  min(close(*t-N*)...close(*t-1*)).
- **Range filter**: range(*d*) = high(*d*) − low(*d*) (daily high-low, matching the source's literal
  definition — not a gap-inclusive true range). Expansion arm requires range(*t-1*) > range(*t-2*);
  contraction arm requires range(*t-1*) < range(*t-2*). Baseline arm: no range condition.
- **Three arms, one hypothesis, evaluated together**: unfiltered baseline, expansion-filtered, contraction-
  filtered. Logged as 3 trials in the variant-budget tracker (not 1) — each is a separately-evaluated rule,
  and under-counting would violate §0.5's trial-logging requirement even though they share one origin.

## 3. What is measured, and what this test is NOT

This is a **markout/forward-return test** (`engine.features.bar_markout`), not a backtest and not a
strategy. It measures whether the signal has genuine forward directional information content, independent
of any stop-loss, position sizing, or execution assumption. **It does not, by itself, produce a tradeable
strategy** — Phase 6 (regime conditioning), Phase 7 (execution method), and Phase 8 (the §0.1 stop/sizing
workflow) all remain required, separate, later steps before anything found here could be deployed. Any
result here is **statistical evidence about signal content** (RESEARCH_RULES.md §6, category 2), not a claim about
profitability.

**Horizons**: 1, 5, 10, 20 trading days forward (fixed holding periods, not the mechanism's own eventual
exit — chosen to span from just past next-day noise to roughly the signal's own formation window).

## 4. Data split (RESEARCH_RULES.md §0.8 — untouched holdout discipline)

**This test uses ONLY the 2020–2023 development block.** 2024 (validation) and 2025 (one-shot holdout) are
not touched. If a result here looks promising, confirming it against 2024 is the next, separately-logged
step — not folded into this same trial.

## 5. Significance testing

`engine.features.significance.block_bootstrap_mean` on each arm × horizon's pooled markouts (H0: mean
markout = 0), block size = 10 trading days (chosen because signals from an N-day-high/low rule can cluster
during a genuine trend, and 10 days is roughly half the shortest multi-day horizon tested — a stated,
reasoned choice, not tuned to the result). Two-sided test, α = 0.05.

## 6. Decision rule, fixed in advance

For **H_expansion** (respectively **H_contraction**) to be considered supported:
1. The filtered arm's mean markout must be statistically significant (α=0.05) at **2 or more of the 4**
   horizons, in the direction implied by the signal (long signals profit from up-moves, short from down).
2. The filtered arm's mean markout at those horizons must **exceed the baseline arm's**, not merely be
   positive in isolation — a filter that doesn't beat the unfiltered baseline adds nothing.
3. **Economic materiality**: the mean markout at the horizon(s) driving the significant result must be at
   least **2.0 MNQ points (8 ticks, ≈$4/contract)** — large enough that it isn't a case of statistically
   significant but economically trivial (this session's explicit warning against confusing statistical and
   economic improvement). This is a stated, pre-decided floor, not fitted to whatever the data shows.

If neither filtered arm clears all three conditions, **both H_expansion and H_contraction are falsified on
this corpus at this test's specifications** — a valuable, reportable negative result per RESEARCH_RULES.md §1, not
grounds to search for a different N, a different range definition, or a different horizon set after seeing
the outcome. Any such follow-up would be a new, separately pre-registered and separately logged trial.

## 7. Staleness gate (RESEARCH_RULES.md §0.7)

N-day high/low breakout systems (Donchian-style) are extremely well-known, decades-old, heavily traded
retail and CTA techniques. A positive result — especially for the unfiltered baseline — must be treated with
elevated skepticism per the staleness gate, not celebrated. This is exactly the kind of result RESEARCH_RULES.md
warns is "priced before a retail-scale system can act on it" until proven otherwise by honest out-of-sample
and cost-net survival, neither of which this markout-only test yet provides.

## 8. Variant budget

3 trials logged against the declared budget of 45 (`config/project_config.yaml`), bringing the cumulative
count to 3/45 once run. Recorded via `engine.variant_budget.log_trial` immediately after each arm's result
is computed — logged regardless of outcome, per the append-only, no-undo design.
