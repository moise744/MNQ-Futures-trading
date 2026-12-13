# MNQ — Phase 5 — Hypothesis AAAAA Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the nineteenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 129 of 135 used before this trial, 6 remaining — 5 remaining after this one.

---

## 1. Mechanism and motivation

**MNQ's own trailing RTH range (day *t*) as a predictor of its own forward RTH range (day *t+1*) — a direct
volatility-clustering (ARCH/GARCH-style) self-persistence test, the single most well-established stylized fact
in financial time-series analysis, now tested specifically for MNQ's own 1-minute-derived intraday RTH-range
construction. Genuinely distinct from every VIX/SKEW/DGS10 external-predictor trial this session (VVVV
through ZZZZ) — this trial uses no external data at all, only MNQ's own already-owned price history.**

**Disclosed scope-check confirming novelty**: `H_VVV_consecutive_bar_momentum_mnq` and
`H_QQQQ_golden_hour_persistence_mnq` both tested **directional (return-sign) persistence**, not
**volatility/range persistence** — a materially different claim (does a positive move predict another
positive move, vs. does a large move predict another large move regardless of direction).
`H_XXXX_vix_level_fwd_rth_range_mnq` tested an *external* predictor (VIX) of forward range; this trial tests
MNQ's *own* trailing range as the predictor — no external data, no publish-lag consideration needed.
`reports/variant_budget_log.jsonl` searched for "autocorrelation," "persistence" (combined with "volatility"
or "range"), and "cluster" (combined with "volatility"): no genuine prior match for this specific claim.

**Mechanism**: realized volatility is well-documented across essentially every liquid financial instrument to
exhibit positive serial autocorrelation ("volatility clustering") — periods of large price swings tend to be
followed by further large swings, and calm periods tend to be followed by further calm periods, reflecting the
persistence of the underlying information flow, participant uncertainty, and liquidity conditions that drive
realized volatility from one day to the next. This is not a novel discovery in general finance, but it has not
been formally tested on this project's own specific MNQ RTH-range construction. **Named loser (RESEARCH_RULES.md
0.6)**: participants sizing risk as if the prior day's own unusually large or small range provides no
information about the next day's likely range, when in fact it is one of the most reliable, well-documented
predictors available.

**Data**: MNQ 1-minute RTH OHLCV corpus only (`build_rth_bars`, `build_daily_rth_range`, both reused, RESEARCH_RULES.md
0.11) — no external data.

## 2. Construction, fixed in advance

- **Predictor**: MNQ's own RTH range on trading day *t* (`daily_range[t]`), z-scored on the dev block's own
  mean/std (frozen, applied unchanged to validation).
- **Outcome**: MNQ's own RTH range on the very next trading day, *t+1* (genuinely sequential, no gap-skipping
  logic needed since both series come from the identical, already-continuous `daily_range` index).
- **Model**: single-predictor OLS, `fwd_rth_range ~ const + trailing_rth_range_z`, fit separately on the dev
  block and validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: `trailing_rth_range_z` coefficient must be **positive** (a larger range today → a larger
range tomorrow) and **statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.**

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** Disclosed in advance,
explicitly and honestly: **this is one of the least surprising claims tested this entire session** —
volatility clustering is a textbook, universally-expected property of financial time series, not a genuine
discovery. The value of this specific trial is narrow and stated plainly: confirming the relationship holds,
with what magnitude, and how stably, for this project's own specific MNQ 1-minute-derived RTH-range
construction and split — a useful, quantified baseline (e.g., for comparison against XXXX's own VIX-based
result, or as a candidate component of a future combined volatility-forecast model) rather than a novel
mechanism discovery.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor, outcome, model, and two-gate decision
rule are all frozen as of this document.
