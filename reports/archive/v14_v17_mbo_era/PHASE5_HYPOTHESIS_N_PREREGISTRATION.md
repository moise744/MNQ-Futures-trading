# Phase 5 — Hypothesis N Pre-Registration: Long-Horizon Sign-Based Time-Series Momentum

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Everything in this document is fixed before
`scripts/phase5_hypothesis_n_test.py` is written or run. Per RESEARCH_RULES.md §0.5/§0.7, none of the definitions,
thresholds, or decision rules below may be changed after seeing results — a change at that point would
require a new, separately-logged trial, not a retroactive edit to this document.

Full mechanism reasoning, literature grounding, and explicit distinction from the already-falsified
Hypothesis A/D lives in `MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` ("Candidate 1 → Hypothesis N"); this document
restates only what is required to run the trial exactly, per this project's own established convention
(Hypothesis A's own pre-registration/results split).

## 1. Origin and mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Source: Moskowitz, Ooi & Pedersen (2012), *Time Series Momentum*, *Journal of Financial Economics* 104(2),
228–250 — a peer-reviewed, 58-market, multi-decade academic result, not a practitioner-book hint (contrast
with Hypothesis A's rank-6 Kevin Davey origin). **Mechanism**: gradual diffusion of new information into
price — slow-reacting fundamental investors and mandate-constrained institutions (the named loser: the slow
side, not an adversely-selected one) under-react to new information, causing continuation for 1–12 months
before a partial reversal beyond ~12 months. Systematic trend-following CTAs are the named beneficiary, and
constitute a real, decades-old asset class — direct evidence the mechanism is real at the asset-class level,
independent of anything tested here.

**Elevated-skepticism disclosure, stated before any result is seen**: a July 2026 working paper
(arXiv:2607.01550, "Is Trend Still Your Friend? A Microstructural Account of the Demise of Short-Term
Trend-Following") finds post-2008 trend PnL has collapsed specifically on small-volatility-normalized-tick
contracts across signal horizons, without the recovery signature ordinary crowding-driven decay would show.
MNQ/NQ is plausibly a small-tick contract by this project's own prior MBO-cycle findings (speed-dominated,
essentially always-one-tick-wide book). This paper's own scope is explicitly short-horizon and does not
confirm or rule out the classic 12-month lookback specifically, and does not name equity index futures — so
this is disclosed as elevated caution, not treated as a disqualifier or a pre-decided outcome.

## 2. Signal definition (fixed, not tuned)

- **Data**: front-month continuous OHLCV, roll-adjusted, resampled to **daily bars** from the 1-minute
  corpus via `engine.corpus.load_continuous_front_month` — identical construction to Hypothesis A/D/E.
- **Lookback set**: L ∈ {63, 126, 252} trading days (~3, 6, 12 months — spanning MOP's own documented
  effective range; a fixed, pre-declared set, not searched over after seeing results).
- **Signal**: `trailing_return(t, L) = close(t-1) / close(t-1-L) − 1`, computed using only data through day
  *t-1* (no lookahead). `side(t, L) = +1` if `trailing_return(t, L) > 0`; `−1` if `< 0`; day excluded from
  that L's signal set if trailing_return is exactly `0`.
- **Three lookbacks, evaluated separately, one hypothesis**: logged as 3 trials in the variant-budget tracker
  (not 1), matching Hypothesis A's own multi-arm convention.

## 3. What is measured, and what this test is NOT

This is a **markout/forward-return test** (`engine.features.bar_markout`), not a backtest and not a
strategy — identical framing to every prior Phase 5 hypothesis. It measures whether the signal has genuine
forward directional information content, independent of any stop-loss, position sizing, or execution
assumption. Phase 6 (regime conditioning), Phase 7 (execution method), and Phase 8 (the §0.1 stop/sizing
workflow) all remain required, separate, later steps before anything found here could be deployed.

**Horizons**: 5, 20, 60 trading days forward (fixed; chosen to span roughly 1 week to 1 quarter, matching
the multi-month holding period MOP's own methodology implies, and materially longer than Hypothesis A's
longest horizon).

## 4. Data split (RESEARCH_RULES.md §0.8 — untouched holdout discipline)

**2020–2023 development block only.** 2024 (validation) and 2025 (one-shot holdout) are not touched. If a
lookback survives falsification here, confirming against 2024 is a separate, later, independently-logged
step — never folded into this trial.

## 5. Significance testing

`engine.features.significance.block_bootstrap_mean` on each L × horizon's pooled markouts (H0: mean markout
= 0). **Block size = 63 trading days** — materially larger than Hypothesis A's 10-day block, deliberately,
because this signal's own sign-persistence timescale (a 12-month trailing-return sign can stay unchanged
for many months) is far longer than a breakout event's; a block size tied only to forward-horizon length
would understate serial dependence and overstate power for this specific signal type. Two-sided test,
α = 0.05.

## 6. Decision rule, fixed in advance

For a given lookback L to be considered supported:
1. At least **2 of the 3** horizons (5d/20d/60d) must be statistically significant (α=0.05), in the
   direction implied by the signal (a `side=+1` day's forward markout should be positive; `side=−1`,
   negative).
2. At those horizons, the mean markout must be at least **2.0 MNQ points** in magnitude (matching Hypothesis
   A's own pre-set materiality floor, for direct comparability across this project's own hypothesis history).

If fewer than 2 lookbacks' horizons clear both conditions, that L is falsified. If all three L values are
falsified, **the candidate as a whole is falsified at this specification** — a valuable, reportable negative
result per RESEARCH_RULES.md §1, not grounds to search for a different L or horizon set after seeing the outcome. Any
such follow-up is a new, separately pre-registered and separately logged trial.

## 7. Honest power disclosure (RESEARCH_RULES.md §0.5 — bets, not bars)

MNQ's owned corpus spans only 6 years; the 2020–2023 development block contains only a handful of genuine
trend-sign regimes at a multi-month lookback (COVID crash, 2021 uptrend, 2022 bear, 2023 recovery). Raw
signal-day counts will be in the hundreds, but the **effective number of independent bets is much closer to
the number of sign-regime changes** — plausibly fewer than 10 over the whole development block. This trial
is very likely underpowered by construction, in the same honest sense Hypothesis D's own retroactive power
analysis found (`PHASE5_POWER_ANALYSIS.md`). **This is disclosed now, not discovered after an inconvenient
result.** A null result should be read as weakly informative given the sample, not as strong disconfirming
evidence; any positive result must be treated as provisional, specifically requiring 2024-validation-block
confirmation before being taken seriously — this caveat governs interpretation of this trial's own result and
is not a license to retry with a relaxed threshold if the result disappoints.

## 8. Staleness gate (RESEARCH_RULES.md §0.7)

Time-series momentum is one of the most widely known, published, and professionally traded systematic
strategies in existence (the CTA/managed-futures industry). A positive result must be treated with the same
elevated skepticism RESEARCH_RULES.md requires of any well-known pattern, compounded by §1's specific, current
(2026) decay evidence for small-tick contracts. A null result would be consistent with, not surprising given,
both the general staleness gate and this specific recent finding.

## 9. Variant budget

3 trials logged against the declared budget of 45 (`config/project_config.yaml`), bringing the cumulative
count from 32/45 to 35/45 once run. Recorded via `engine.variant_budget.log_trial` immediately after each
lookback's result is computed — logged regardless of outcome, per the append-only, no-undo design.
