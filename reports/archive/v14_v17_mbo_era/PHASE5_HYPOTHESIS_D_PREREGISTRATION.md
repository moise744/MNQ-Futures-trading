# Phase 5 — Hypothesis D: Mechanism Development + Pre-Registration
## Breakout Timing Conditioned on Low ADX (Trend-Strength) Precondition

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Candidate #132 (`PHASE1_ENTRYEXIT_NOTES.md` Entry #4) was logged as "distinctive, counter-intuitive,
falsifiable... requires an independently stated reason (beyond the author's own unsourced failure-rate
statistic) before being taken seriously, per RESEARCH_RULES.md §0.6." This document does that independent work.

## 0. Honest recalibration of "novelty" before proceeding

`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §6 recommended this candidate partly on the grounds it was "not
seen elsewhere in the corpus" — true, but only within this project's five-book reading corpus. **ADX is one
of the most widely known technical trend-strength indicators in existence**, and "trade breakouts only when
ADX signals a non-trending state" is a documented pattern among trend-following systems seeking early entry.
This is more distinctive *relative to the three ideas already tested* (a plain breakout, a shock-continuation
signal, and a plain opening-range breakout), not an obscure or uncrowded idea in the broader trading world.
The staleness gate (§0.7) applies with real force here too — stated plainly before any result exists, not
retrofitted afterward.

## 1. Relationship to Hypothesis A (already falsified) — stated honestly, not concealed

This shares a family resemblance with Hypothesis A's range-contraction arm (also falsified): both condition
a breakout on a "quiet before the move" precondition. **They are not the same test.** Hypothesis A compared
only the prior 2 days' raw high-low range; ADX(15) is a smoothed, 15-period, direction-aware measure of
trend strength — a market can show low 2-day range expansion/contraction noise while still having high ADX
(an established trend with a brief pause), or vice versa. This is a genuinely different signal construction,
not Hypothesis A retested under a new name. That said, both ideas failing would build a broader (not
conclusive) case that "quiet-before-breakout" preconditions generally don't help on MNQ at this bar
frequency — worth synthesizing explicitly once this result exists, not assumed in advance.

## 2. Mechanism (RESEARCH_RULES.md §0.6 — name the loser, independently derived)

During a sustained low-ADX (non-trending, range-bound) period, market participants oriented toward
range-bound/mean-reversion behavior (short-volatility positioning, options premium sellers structurally
betting against a large directional move, systematic mean-reversion strategies) accumulate conviction and
capital committed to that view — the longer the consolidation persists, the larger this accumulated base of
range-bound positioning becomes. **Named loser**: these range-bound-oriented participants. When a breakout
is confirmed from a genuinely low-ADX state, it invalidates a *larger* base of accumulated complacent
positioning than an equivalent breakout emerging from an already-trending (high-ADX) market, where
trend-following participants are already positioned correctly and there is comparatively little "surprise
inventory" left to force out. The forced unwinding of this larger low-ADX-accumulated base is the proposed
source of continuation. This is independent of, and does not rely on, the source's own unsourced "70-80% of
breakouts fail" claim.

## 3. Signal definition (fixed, not tuned; reuses Hypothesis A's conventions where identical)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only — identical
  pipeline and window to Hypothesis A.
- **Breakout**: the exact same N=20-trading-day close breakout as Hypothesis A (candidate #8/#41/#140) —
  reused deliberately, not re-chosen, both for internal consistency and to avoid introducing a new,
  unlogged parameter choice.
- **ADX filter**: 15-period Wilder ADX (`engine.features.adx.adx`, period=15 — the source's own stated
  parameter, not fitted), evaluated using ADX(*t-1*) (the day *before* the breakout signal, so the filter
  value is knowable before the breakout closes — no lookahead). Signal is only taken if ADX(*t-1*) < 20 —
  the source's own stated threshold, not tuned.
- **Baseline: reused directly from Hypothesis A's already-computed, already-logged unfiltered baseline arm**
  (`PHASE5_HYPOTHESIS_A_RESULTS.md` §2: −6.59/−6.10/+16.51/−31.59 points at 1d/5d/10d/20d) — identical
  underlying signal construction (same N=20 breakout, no filter), so recomputing it would risk a subtle
  implementation mismatch for no benefit. This is a deliberate, disclosed reuse, not new evidence.
- **Horizons**: 1, 5, 10, 20 trading days — identical to Hypothesis A, for direct comparability.

## 4. Significance testing

`block_bootstrap_mean` on the ADX-filtered arm's pooled markouts, block size = 10 trading days — identical
to Hypothesis A's choice (same horizon set, same reasoning). Two-sided test, α = 0.05.

## 5. Decision rule, fixed in advance

**H_D (low-ADX breakout continuation) is supported if:**
1. Statistically significant (α=0.05) at **2 or more of the 4** horizons, in the signal direction.
2. Exceeds Hypothesis A's already-logged unfiltered baseline at those horizons.
3. **Economic materiality**: excess over baseline ≥ **2.0 MNQ points** — identical floor to A/B/C, kept
   constant across this project's hypotheses as a fixed, instrument-level judgment.

If not met, **H_D is falsified at this specification** — closed, not queued for a different ADX period,
threshold, or breakout window after seeing results.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 6/45 once run.
