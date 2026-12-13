# Phase 5 — Hypothesis G: Mechanism Development + Pre-Registration
## Intraday Reversal After a Detected Price Shock (candidate #147)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Candidate #147 was surfaced as an incidental, unplanned observation during Hypothesis B's test (the 1-day
horizon showed nominally significant reversal, in the direction opposite to what B's own continuation
hypothesis predicted) and was explicitly logged as requiring its own mechanism and independent
pre-registration before ever being tested (`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md`). It was deliberately
held back for two full hypothesis cycles (D, E, F) to avoid looking like an immediate pursuit of that
tempting result.

## 0. Design choice informed by the power analysis, stated explicitly

`reports/PHASE5_POWER_ANALYSIS.md` found this project's daily-bar Phase 5 tests (Hypotheses A/D/F,
31–352 signals) substantially underpowered — even true effects far above the materiality floor were
detected only 10–30% of the time. Hypothesis B's own incidental reversal observation was itself a
daily-bar, small-sample (n=207) result. Rather than re-testing reversal at daily resolution again, **this
hypothesis is deliberately re-derived at intraday (1-minute) resolution**, both because (a) it produces a
far larger sample, directly addressing the power concern, and (b) as argued below, the proposed mechanism
(transient liquidity-provision price impact) is a microstructure phenomenon that operates on a timescale of
minutes, not days — the daily-horizon version tested incidentally in B was arguably not even the right
timescale for this mechanism in the first place. This is a redesign motivated by independent methodological
evidence, not a retry of B's specific result.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

A sudden, sharp intraday price move (a burst of aggressive order flow, a large order absorbing available
liquidity, or a rapid reaction to a fast-moving headline) creates a temporary order-flow imbalance.
Liquidity providers who absorb the imbalance — taking the other side of urgent, liquidity-demanding orders
— require compensation for the inventory and adverse-selection risk of doing so, typically reflected in a
price that moves further than the move's genuine, permanent informational content justifies. As the
immediate order-flow pressure subsides, liquidity providers unwind their now-favorable inventory position,
and price partially reverts toward its pre-shock level — the standard microstructure distinction between a
transient (impact-driven, mean-reverting) and permanent (information-driven, persistent) price-move
component. **Named loser**: participants who transacted urgently during the shock itself, paying the
temporary impact/liquidity premium that is compensated for by the subsequent reversion — momentum-chasing
participants who extend the move in its immediate aftermath are a closely related, overlapping loser
category.

**Staleness gate and a genuine, distinct limitation, both stated in advance (§0.7)**: transient-impact
reversion is a well-established microstructure phenomenon and, unlike most ideas tested so far, is
predominantly *exploited by market makers and HFT liquidity providers*, not retail systems — this project's
own archived v14.0 research cycle found MNQ's touch structurally dominated by co-located speed, specifically
for *passive, queue-position-dependent* execution. This test, being long/short via presumed market-style
entry (not queue-dependent passive resting orders), is not subject to that exact same finding, but the
underlying concern — that any genuine edge here may be predominantly captured by faster participants before
a retail-speed system could act — is real and should temper any positive result's interpretation. This
markout test measures whether forward-return information exists at all; it says nothing about whether this
project could economically capture it (a Phase 7 execution-method question).

## 2. Signal definition (fixed, not tuned)

- **Data**: front-month continuous 1-minute OHLCV, roll-adjusted, `engine.corpus.load_continuous_front_
  month`, 2020–2023 development block only.
- **Shock detection**: `engine.features.structural_breaks.cusum_filter_with_direction` applied to 1-minute
  log returns. **Threshold = 2 standard deviations of the 2020–2023 window's own 1-minute log returns**
  (same convention as Hypothesis B, recomputed from this window alone to avoid leaking 2024–2025
  information — consistent methodology, not a new choice).
- **Signal (reversal)**: opposite direction from the triggering CUSUM branch — short after an upside shock,
  long after a downside shock. (Contrast with Hypothesis B, which tested continuation — the same direction
  as the trigger. This is the mirror-image test, at a different, independently-motivated timescale.)
- **Horizons**: 5, 15, 30, 60 minutes forward (bar-position offsets) — matching the horizon style already
  used for Hypothesis C's intraday test, for comparability.

## 3. Baseline this must beat

Same convention as Hypotheses B/E/F: unconditional mean forward return at each horizon across every bar in
the 2020–2023 window (not conditioned on a detected shock) — the reversal arm must exceed this, not merely
be positive in isolation.

## 4. Significance testing

`block_bootstrap_mean`, block size = 30 minutes (matching Hypothesis C's convention for the same horizon
range — CUSUM events at 1-minute resolution can cluster heavily during a single volatility burst, more so
than at daily resolution, so a meaningful block size relative to the horizon range is important here).
Two-sided test, α = 0.05.

## 5. Decision rule, fixed in advance

**H_G (intraday post-shock reversal) is supported if:**
1. Statistically significant (α=0.05) at **2 or more of the 4** horizons, in the reversal direction.
2. Exceeds the unconditional baseline at those horizons.
3. **Economic materiality**: excess over baseline ≥ **2.0 MNQ points** — the same floor used throughout
   this project's Phase 5 hypotheses, kept constant regardless of horizon or sample size.

If not met, **H_G is falsified at this specification** — closed, not queued for a different threshold,
horizon set, or detection method after seeing results.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 9/45 once run.
