# MNQ — Phase 5 — Hypothesis CCCCC Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the twenty-first hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 131 of 135 used before this trial, 4 remaining — 3 remaining after this one.

---

## 1. Mechanism and motivation

**XAU/USD's own recent realized range (a cross-asset, REALIZED volatility measure) as a predictor of MNQ's
own forward RTH range — genuinely distinct from every volatility-spillover source tested this session (VIX
and SKEW: options-*implied* volatility; DGS10: a single bond yield's own shock magnitude, not a full asset's
own realized trading range).**

**Disclosed scope-check confirming novelty**: `H_KKK_gold_risk_appetite_mnq` tested gold's own **return** as
a risk-appetite signal predicting MNQ's forward **return direction** (closed NOT SUPPORTED, wrong-signed) — an
entirely different predictor (return, not range) and outcome (direction, not magnitude) from this trial.
`reports/variant_budget_log.jsonl` searched for "gold"/"xau" combined with "range"/"volatility": no match.
Genuinely untested combination.

**Mechanism**: during periods of genuine, broad macro/risk-sentiment stress, multiple asset classes — including
both a safe-haven metal (gold) and equity indices (MNQ) — often experience elevated realized volatility
simultaneously, driven by a common underlying information/uncertainty shock, not by either asset causing the
other. This trial tests whether gold's own already-realized trading range on a given day carries genuine
forward information about MNQ's own volatility the next trading day — a REALIZED, not implied, cross-asset
volatility-spillover channel, complementary to (not a repeat of) this session's already-closed
options-implied-volatility investigation (VIX SUPPORTED, SKEW and DGS10 NOT SUPPORTED,
`reports/PHASE5_HYPOTHESIS_ZZZZ_RESULTS.md`). **Named loser (RESEARCH_RULES.md 0.6)**: participants sizing MNQ risk
without reference to a genuine, already-observable broad-market stress signal visible in gold's own price
action the prior day.

**Data**: XAU/USD 1-minute corpus (`engine/xauusd_corpus.py`, already owned, RESEARCH_RULES.md 0.11/0.24 — reused as a
cross-asset predictor for an MNQ hypothesis, not a XAU/USD-track hypothesis; the XAU/USD-track's own volume-ban
policy, RESEARCH_RULES.md 0.24 point 3, is not implicated since only price range is used), joined with MNQ 1-minute RTH
OHLCV (`build_rth_bars`, `build_daily_rth_range`, reused).

## 2. Construction, fixed in advance

- **Predictor**: gold's own trading range on UTC calendar day *t* — `max(high) − min(low)` across that day's
  full 1-minute bars (gold trades near-continuously; no RTH restriction applied, matching the instrument's own
  OTC, near-24-hour nature), z-scored on the dev block's own mean/std (frozen, applied unchanged to
  validation).
- **Outcome**: MNQ's own RTH range on the next available MNQ trading day strictly after day *t* (identical
  next-available-day lookup logic already established this session, reused directly).
- **Model**: single-predictor OLS, `fwd_rth_range ~ const + gold_range_z`, fit separately on the dev block and
  validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: `gold_range_z` coefficient must be **positive** (a larger gold range → a larger forward MNQ
range) and **statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.**

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** Disclosed in advance:
given this session's own closed finding that neither SKEW (tail-hedging demand) nor DGS10 (bond-market shock
magnitude) extended VIX's own cross-market spillover pattern, the prior for this trial finding something is
not high — but gold's own REALIZED range is a genuinely different kind of measurement (an asset's own actual
trading outcome, not a derivative-market-implied expectation), worth checking on its own terms rather than
assumed to fail by association with the two already-closed implied-measure attempts.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor, outcome, model, and two-gate decision rule
are all frozen as of this document.
