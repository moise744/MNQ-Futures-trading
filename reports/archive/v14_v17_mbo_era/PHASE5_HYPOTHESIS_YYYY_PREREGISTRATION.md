# MNQ — Phase 5 — Hypothesis YYYY Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the seventeenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 127 of 135 used before this trial, 8 remaining — 7 remaining after this one.

---

## 1. Mechanism and motivation

**CBOE SKEW index level as a forward-volatility predictor for MNQ's own intraday RTH range — a genuinely
distinct predictor from Hypothesis XXXX's own just-SUPPORTED VIX-level test, testing whether the same
outcome-variable family (forward realized volatility) generalizes to a second, materially different
options-implied risk measure.**

**Disclosed scope-check confirming novelty**: `scripts/skew_regime_evidence_gathering.py`
(Discovery-phase only, not pre-registered — per the multivariate-search script's own summary, "SKEW: wrong
sign") tested elevated SKEW predicting below-average forward **RETURN** (a downside-risk/directional
warning claim, per the cited SKEW literature) — an entirely different outcome variable from this trial's own
forward **RTH range**. `reports/variant_budget_log.jsonl` searched for "skew": no match. Genuinely untested
as a volatility/range predictor.

**Mechanism**: unlike VIX (the overall level of expected volatility, priced from at-the-money options), SKEW
measures the relative price of far out-of-the-money puts vs. calls — a measure of tail-hedging demand
specifically, not overall expected volatility. Two days can show an identical VIX with very different SKEW.
If elevated tail-hedging demand (high SKEW) reflects genuine informed concern about a low-probability, large
downside move, that concern should — like VIX — manifest as elevated realized price swings in the days that
follow, via the same broad-market volatility-spillover channel already confirmed for VIX in Hypothesis XXXX.
**Named loser (RESEARCH_RULES.md 0.6)**: participants sizing risk as if a "typical" range applies when the options
market is signaling unusually elevated tail-hedging demand.

**Data**: `data/skew/skew_daily_2020_2025.csv` (already owned — built for the already-closed Discovery-phase
SKEW-regime thread, RESEARCH_RULES.md 0.11), joined with MNQ 1-minute RTH OHLCV (`build_rth_bars`,
`build_daily_rth_range`, reused, RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Predictor**: SKEW close on trading day *t* (`skew_close` column), z-scored on the dev block's own
  mean/std (frozen, applied unchanged to validation). SKEW is published same-day, so this is causally known
  before day *t+1*'s RTH session — identical timing logic to XXXX (no publish lag needed).
- **Outcome**: MNQ's own RTH range on the next available trading day (identical next-available-day lookup
  logic to XXXX, reused directly, RESEARCH_RULES.md 0.11).
- **Model**: single-predictor OLS, `fwd_rth_range ~ const + skew_close_z`, fit separately on the dev block and
  validation block (identical structure to XXXX).
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: `skew_close_z` coefficient must be **positive** (elevated SKEW → larger forward range) and
**statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.**

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** Disclosed in advance:
given XXXX's own just-confirmed VIX result, a SKEW result in the same direction would corroborate a broader
"options-implied risk generally predicts MNQ's forward range" pattern rather than a genuinely novel discovery
— still worth confirming or falsifying on its own terms, since SKEW and VIX are not perfectly correlated and
could plausibly diverge (SKEW capturing a materially different risk dimension). A NULL or wrong-signed result
here would be equally informative, distinguishing "any options-implied risk measure works" from "specifically
overall implied volatility level, not tail-hedging demand, is what predicts forward range."

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor, outcome, model, and two-gate decision
rule are all frozen as of this document.
