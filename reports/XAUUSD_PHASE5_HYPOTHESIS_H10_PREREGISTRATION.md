# XAU/USD Phase 5 — Hypothesis H10 Pre-Registration: Day-of-Week Effect (with a Built-In Confound Check)

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate — full staleness-gate caution, explicit confound check required

Phase 1 candidate **#11** (day-of-week effects), ranked #10 in the Phase 4 queue, explicitly flagged there for full staleness-gate scrutiny (0.7) and a standing instruction to actively check for a MNQ-track-style confound before trusting any positive result. The precedent, restated here rather than merely cited: on the MNQ track, an apparently "real, robust" monthly-OpEx volatility finding (p=0.0004) was later found, via a genuine control the original test never ran, to actually be a **generic day-of-week pattern present on every weekday**, not a real OpEx-specific effect — OpEx Fridays and ordinary Fridays were statistically indistinguishable once the right control was run. **This pre-registration builds the equivalent control in from the start**, rather than risking the same mistake and catching it only after the fact.

## 2. Mechanism and named loser (0.6)

Weekly-cycle information/flow patterns are a standard candidate mechanism: weekend information accumulation could produce a Monday reaction; pre-weekend de-risking (reducing exposure ahead of the corpus's own verified weekly gap, Phase 2 §1.2) could produce a Friday effect. **No single day is asserted in advance as the one that will show an effect** — this pre-registration tests all five weekdays and treats the *pattern* across all five as part of the evidence, not just whichever single day happens to look best.

## 3. Construction and confound-check design — frozen, no parameter search

1. `daily_return[t] = gold_close[t] - gold_close[t-1]`, bid-close-based (2008-01-01 → 2018-12-31 — daily granularity, same liquidity-conscious restriction as this track's other daily-scale hypotheses).
2. Day-of-week assigned via `engine/features/xauusd_sessions.py`'s `day_of_week` (`America/New_York`, DST-aware).
3. For **each** of the five weekdays independently: `block_bootstrap_difference(returns_on_that_day, returns_on_all_other_days, block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)` — five separate tests, all five run and all five reported, regardless of outcome.
4. **Bonferroni correction for five simultaneous comparisons**: the per-test significance threshold is **p < 0.01** (0.05 / 5), not the uncorrected 0.05 used elsewhere in this track's single-hypothesis tests — an explicit, pre-registered multiple-testing correction (RESEARCH_RULES.md 0.5) for the fact that this hypothesis inherently tests five things at once, not one.

## 4. Decision rule — the confound check is not a separate step, it is built into the rule itself

- **Zero of the five days clear p < 0.01 → FALSIFIED.** No day-of-week effect detected.
- **Exactly one day clears p < 0.01 → proceed to Gate 2** (cost-net check, below) for that specific day only — a single isolated day surviving Bonferroni correction is the credible pattern a genuine, day-specific effect should produce.
- **More than one day clears p < 0.01 → FALSIFIED, explicitly flagged as a suspected confound**, not reported as a finding for any of the days involved — multiple days showing a significant deviation is itself the exact pattern that fooled the MNQ track's original OpEx analysis (a generic, non-day-specific phenomenon, not a real single-day effect). This is a decisive, not a soft, outcome: no day among the flagged set proceeds to Gate 2, and no follow-up "which one is the real one" investigation is performed as part of this hypothesis (that would be exactly the kind of post-hoc searching this rule exists to prevent).

**Gate 2** (only reached if exactly one day clears Gate 1): mean return on that day (in its own observed sign) tested against the mean worst-case round-trip spread cost for a 1-day hold entered/exited on that specific weekday's own bars.

- Gate 2 mean ≤ cost → **Category B**.
- Gate 2 mean > cost → **Category C**.

## 5. Variant-budget logging

`hypothesis_id="XAU_H10_day_of_week"`, phase 5, trial 10 of the declared 50 — logged as **one** trial despite testing five days, since the five-way test and its Bonferroni correction were pre-registered together as a single hypothesis, not five separate look-ups (0.19).

## 6. What would make this a new hypothesis rather than a variant (0.19)

Testing a specific single day chosen after seeing this result, a different correction method, or a different sample period would each be a new, separately-logged variant.

## Addendum (2026-08-10, pre-decision, disclosed rather than silently applied)

The implementation initially reused `engine/features/xauusd_sessions.py`'s `day_of_week` helper, which converts each timestamp to `America/New_York` local time before taking the day name. Applied to an already-UTC-daily-resampled bar (timestamped at UTC midnight), this systematically shifted every Friday bar into the Thursday bucket and left Friday empty — caught immediately via a crash (empty sample) before Gate 1 completed, not after seeing an unwanted result. **Fixed**: day-of-week is derived directly from each daily bar's own UTC calendar date, a stated, disclosed construction choice (UTC trading day, not NY trading day) — Section 3 above is retained as originally written for the audit trail; this addendum documents the one implementation correction made before any decision was reached. No test parameter, threshold, or decision rule was altered.
