# MNQ — Phase 5 — Hypothesis ZZZZ Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the eighteenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 128 of 135 used before this trial, 7 remaining — 6 remaining after this one.

---

## 1. Mechanism and motivation

**10-year Treasury yield SHOCK MAGNITUDE (|day-over-day change|, not level, not signed direction) as a
forward-volatility predictor for MNQ — a rate-market analogue to Hypothesis XXXX's own equity-options-market
(VIX) volatility-spillover finding, testing a genuinely different market (bonds, not options) as the source of
the volatility signal.**

**Disclosed scope-check confirming novelty**: three prior trials used the 10-year real yield (DFII10, TIPS)
or the 2-year nominal yield (DGS2), all testing signed **level or change** vs. forward **RETURN direction**:
`H_GGG_real_yield_direct_mnq` (DFII10 level, same-day return), `H_SS_real_yield_vs_mnq`/`H_TT_...` (DFII10
change, forward return), `H_ZZ_2yr_yield_vs_mnq` (DGS2 change, forward return). **None used the raw nominal
10-year yield (DGS10, not the TIPS/real-yield variant)**, and **none used |change| as a shock-magnitude
measure rather than a signed directional predictor**, and **none used forward RTH range as the outcome**
(matching the same genuinely new outcome-variable pattern established by XXXX/YYYY this session).
`reports/variant_budget_log.jsonl` searched for "dgs10": no match. Genuinely untested combination.

**Mechanism**: a large day-over-day move in the 10-year Treasury yield — in either direction — reflects a
genuine, sudden repricing of the risk-free discount rate used to value long-duration cash flows. The
Nasdaq-100 (MNQ's own underlying index) is disproportionately weighted toward long-duration growth/technology
companies, whose valuations are unusually sensitive to discount-rate shocks (the same well-established
mechanism already used to motivate GGG/SS/TT/ZZ's own directional tests). **This trial's own distinct claim**:
regardless of which direction rates moved, a genuine shock (large |change|) should produce elevated realized
price *swings* the following day as market participants reprice — a magnitude/volatility claim, not a
directional one. **Named loser (RESEARCH_RULES.md 0.6)**: participants sizing risk as if a "typical" day's range
applies immediately following an unusually large rate-market repricing shock.

**Data**: `data/external_macro/fred_dgs10.csv` (already owned, 1962-2026 coverage — RESEARCH_RULES.md 0.11), joined
with MNQ 1-minute RTH OHLCV (`build_rth_bars`, `build_daily_rth_range`, reused).

## 2. Construction, fixed in advance

- **Predictor**: `|DGS10[t] − DGS10[t-1]|` (absolute day-over-day change in the 10-year nominal Treasury
  yield), z-scored on the dev block's own mean/std (frozen, applied unchanged to validation). Treasury yields
  are published same-day (market close), so this is causally known before day *t+1*'s RTH session.
- **Outcome**: MNQ's own RTH range on the next available trading day after the yield observation date
  (identical next-available-day lookup logic to XXXX/YYYY, reused directly, RESEARCH_RULES.md 0.11).
- **Model**: single-predictor OLS, `fwd_rth_range ~ const + abs_dgs10_change_z`, fit separately on the dev
  block and validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: `abs_dgs10_change_z` coefficient must be **positive** (larger yield shock → larger forward
range) and **statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.**

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** Disclosed in advance:
this trial deliberately tests a bond-market (rates) shock as the volatility-spillover source, genuinely
distinct in market origin from XXXX's equity-options-market (VIX) source and YYYY's tail-hedging-demand
(SKEW) source — a SUPPORTED result would extend this session's own emerging "cross-market volatility
spillover" pattern to a third, structurally different source market; a NOT SUPPORTED result would suggest the
spillover channel confirmed for VIX is specific to options-market risk pricing, not a general "any large
cross-market shock predicts MNQ range" phenomenon.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor (absolute value, not signed), the outcome,
the model, and the two-gate decision rule are all frozen as of this document.
