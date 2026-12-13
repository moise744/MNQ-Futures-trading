# MNQ — Phase 5 — Hypothesis XXXX Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the sixteenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 126 of 135 used before this trial, 9 remaining — 8 remaining after this one.

---

## 1. Mechanism and motivation

**VIX level as a volatility-persistence/spillover predictor of MNQ's own next-day intraday RTH range — a
genuinely new outcome variable (range/volatility, not return), distinct from every prior VIX-related trial on
this project.**

**Disclosed scope-check confirming novelty**: two prior VIX-related trials exist on this project, both testing
a different claim entirely:
- `H_III_vix_spike_exhaustion_reversion_mnq`: tests an acute VIX SPIKE (a large day-over-day change) predicting
  next-day **return direction** (a bounce, via forced/mechanical-selling exhaustion) — a directional reversal
  claim, closed NOT SUPPORTED (wrong-signed).
- `H_CCC_monday_rth_vix_regime`: uses VIX only as a **regime-conditioning filter** on the already-existing
  Monday-RTH signal (elevated ≥20 vs. calm <20), not a standalone volatility forecast.

**This trial tests neither of those claims.** It is a direct, standard volatility-persistence/spillover test:
does the VIX's own LEVEL (not a spike, not a change, not a filter on another signal) forecast MNQ's own
forward intraday range — a materially different, well-established literature-backed relationship (implied
volatility indices are known to correlate with, and often lead, subsequent realized volatility; broad-market
volatility measured via SPX options tends to co-move with Nasdaq-100 volatility given the two indices' own
large common-constituent overlap).

**Mechanism**: elevated market-wide implied volatility (VIX) reflects genuine uncertainty priced into the
options market by informed participants — this uncertainty, when real, should manifest as larger realized
price swings across the broad market in the days that follow, not just in the S&P 500 itself but in the
highly-correlated Nasdaq-100/MNQ given the two indices' own substantial common exposure. **Named loser (RESEARCH_RULES.md
0.6)**: participants sizing risk or setting stops as if a "typical" day's range applies when VIX is
signaling elevated broad-market uncertainty are structurally exposed to larger-than-expected adverse
excursions.

**Data**: `data/external_macro/fred_vixcls.csv` (already owned, used in two prior trials — RESEARCH_RULES.md 0.11),
joined with MNQ 1-minute RTH OHLCV (`build_rth_bars`, `build_daily_rth_range`, both reused from
`scripts/phase5_hypothesis_sss_1min_volatility_expansion.py` and
`scripts/phase5_hypothesis_vvvv_cot_concentration_rth_range.py`, RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Predictor**: VIX close on trading day *t*, z-scored on the dev block's own mean/std (frozen, applied
  unchanged to validation). VIX closes same-day as equities, so this is causally known before day *t+1*'s RTH
  session opens — no publish lag needed (unlike the weekly-cadence, lag-published CFTC COT data used in
  VVVV/WWWW).
- **Outcome**: MNQ's own RTH range (day *t+1*'s RTH high − RTH low) — the very next trading day, genuinely
  sequential, causal by construction.
- **Model**: single-predictor OLS (or equivalently, Pearson correlation — reported both), `fwd_rth_range ~
  const + vix_close_z`, fit separately on the dev block and validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass. Daily resolution (not weekly, unlike VVVV/WWWW) — a materially larger, better-powered sample
  than either COT-based trial this session.

## 3. Decision rule

**Gate 1 (dev)**: VIX coefficient must be **positive** (elevated VIX → larger forward range) and
**statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on the 2024
validation block alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.** Two-gate structure (no materiality-floor gate), matching this session's
established convention for volatility/range regression tests (VVVV, WWWW).

## 4. Honest scope statement

**This is explicitly a raw EDGE-layer test (RESEARCH_RULES.md 0.2), not a trading signal.** Even if SUPPORTED, this
establishes only that VIX carries forward-volatility information for MNQ specifically — no entry/direction rule
is implied. **Disclosed in advance**: this specific relationship (VIX predicting forward realized volatility)
is one of the more well-established, less speculative claims tested this session — a positive result here
would be less surprising than most of this session's other findings, and should not be over-interpreted as a
uniquely powerful discovery merely for clearing significance; the value is in confirming it holds specifically
for MNQ's own intraday RTH range (not SPX-level realized vol, which the literature already covers extensively).

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor, the one-day-forward outcome, the
single-predictor model, and the two-gate decision rule are all frozen as of this document.
