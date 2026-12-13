# Phase 5 — Hypothesis B Pre-Registration: Structural-Break "Slow Regime Recognizer" Continuation

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before `scripts/phase5_hypothesis_b_test.py`
is written or run. Thresholds and decision rule are derived independently here, not copied from Hypothesis A
(`PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`) — reused only where directly comparable (the horizon set, for
comparability across this project's own hypotheses) and re-derived everywhere the mechanism differs.

## 1. Origin and mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Source: `PHASE1_KNOWLEDGE_MAP.md` candidate #47, from AFML Ch.17 (structural-break/explosiveness testing).
**Mechanism**: when a genuine regime transition occurs (e.g., a shift severe enough to register as a
significant, sustained directional move), market participants who are slow to recognize the transition act
irrationally — they hold or add to positions built for the old regime, in denial that the transition is
real, and are eventually forced to capitulate/stop out as the new regime persists. The named loser is this
slow-to-adjust participant. **Testable implication**: after a detected structural break, price should
continue to move in the direction of the break (continuation), beyond what pure market drift alone would
predict, as the slow-adjusting participants are progressively forced out.

This is a genuinely different mechanism from Hypothesis A's breakout test — H_A concerned a *level* being
crossed (an N-day high/low); H_B concerns a *detected shock/regime change* (a cumulative-return threshold
being crossed), a different signal type entirely, so its own thresholds are derived fresh below rather than
inherited.

## 2. Signal definition (fixed, not tuned)

- **Data**: front-month continuous OHLCV, roll-adjusted, resampled to **daily bars**, 2020–2023 development
  block only. Same data pipeline as Hypothesis A, for consistency and because no infrastructure gap exists
  requiring a different frequency here.
- **Break detection**: `engine.features.structural_breaks.cusum_filter_with_direction`, applied to daily log
  returns. **Threshold = 2 standard deviations of daily log returns, computed from the 2020–2023 window
  itself** (not the full 2020–2025 corpus used in Phase 2's exploratory regime check, `PHASE2_
  FFD_CORWINSCHULTZ_REGIME.md` — reusing a threshold derived partly from 2024–2025 data would leak
  future-window information into a test restricted to the development block). The "2 standard deviations"
  *convention* is kept identical to Phase 2's already-used, already-reasoned choice; only the *window* the
  threshold is computed from changes, to respect the 0.8 holdout boundary.
- **Signal**: on each day a CUSUM event fires, the signal's side matches the triggering branch — long (+1)
  if the S+ (upside) branch fired, short (−1) if S− (downside) fired. This tests **continuation**, the
  mechanism's own stated implication, not reversal.

## 3. What is measured, and the baseline this must beat

Same markout methodology as Hypothesis A (`engine.features.bar_markout`, forward horizons **1, 5, 10, 20
trading days** — identical horizon set, kept for direct comparability across this project's own hypotheses,
not because the mechanism requires it).

**Baseline control, derived specifically for this mechanism**: MNQ has real secular drift over the sample
(index futures), so a CUSUM-triggered continuation signal could show a "positive" result that is really just
generic market beta, not a genuine post-break effect — the same logic Hypothesis A applied by requiring its
filtered arms to beat an unfiltered baseline. Here, the baseline is the **unconditional mean forward return
at each horizon across every day in the 2020–2023 window** (i.e., what a constant-long exposure would have
captured on average) — the CUSUM-conditioned, direction-matched markout must exceed this, not just be
positive in isolation.

## 4. Data split

**2020–2023 development block only.** 2024 and 2025 are not touched, exactly as in Hypothesis A.

## 5. Significance testing

`block_bootstrap_mean` on the CUSUM arm's pooled markouts (H0: mean = 0), block size = 10 trading days
(same reasoning as Hypothesis A: roughly half the longest horizon, chosen because CUSUM events can cluster
during a single volatility burst, producing overlapping-window correlation the block bootstrap must
account for). Two-sided test, α = 0.05.

## 6. Decision rule, fixed in advance

**H_B (slow-regime-recognizer continuation) is supported if:**
1. The CUSUM continuation arm's mean markout is statistically significant (α=0.05) at **2 or more of the 4**
   horizons, in the continuation (signal) direction.
2. At those horizons, the CUSUM arm's mean markout must **exceed the unconditional baseline drift** for the
   same horizon, by at least the materiality floor below — not merely be positive.
3. **Economic materiality**: the CUSUM arm's mean markout, net of the baseline, must be at least **2.0 MNQ
   points (8 ticks, ≈$4/contract)** at the qualifying horizon(s) — identical floor to Hypothesis A, kept
   the same because it reflects a fixed, instrument-level cost/materiality judgment (MNQ's own tick value),
   not something that should vary by hypothesis.

If these are not met, **H_B is falsified at this specification** — a valid, reportable negative result, not
grounds to try a different threshold, a different window, or a different horizon set after seeing the
outcome. Any such variation is a new, separately pre-registered trial.

## 7. Staleness gate (RESEARCH_RULES.md §0.7)

Structural-break/momentum-after-shock effects are a known, studied class of phenomenon (momentum and
post-event drift are extensively documented in academic and practitioner literature), though CUSUM-based
detection specifically is less commonly retail-traded than a plain breakout system. Elevated scrutiny still
applies to any positive result — this is not a novel, uncrowded corner of the idea space.

## 8. Variant budget

1 trial (the CUSUM continuation arm; the unconditional baseline is a fixed reference computation, not a
separately "tried" rule variant, so it is not logged as its own trial). Logged via
`engine.variant_budget.log_trial`, bringing the cumulative count to 4/45 once run.
