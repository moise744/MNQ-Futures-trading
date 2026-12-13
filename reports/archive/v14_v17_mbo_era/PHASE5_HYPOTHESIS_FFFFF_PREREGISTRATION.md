# MNQ — Phase 5 — Hypothesis FFFFF Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the twenty-fourth and final hypothesis under the current 135-trial ceiling for the MNQ Scalping
Edge Discovery sub-direction (RESEARCH_RULES.md §0.25). MNQ variant budget: 134 of 135 used before this trial, 1
remaining — 0 remaining after this one.

---

## 1. Mechanism and motivation

**VIX level (day t) vs. MNQ's own CUMULATIVE forward RTH range over the next 5 trading days — a genuine
horizon-generalization test of Hypothesis XXXX's own already-validated next-day finding, motivated directly
by a real, identifiable gap in this session's own prior Stage 2 engineering work, not a re-test or a filler
trial.**

**Why this is a genuinely new, well-motivated question, not a repeat**: Hypothesis XXXX validated VIX as a
predictor of MNQ's forward range exactly one trading day ahead. All three of this session's own Stage 2
engineering explorations (`PHASE6_MONDAY_RTH_VIX_SCALED_SIZING.md`, `PHASE6_HS_VIX_SCALED_SIZING.md`,
`PHASE6_HS_VIX_SCALED_STOP_WIDTH.md`) applied that identical *next-day-calibrated* model within H_S's own
**5-day hold**, without ever checking whether VIX's own predictive power actually extends across that full
window or decays sharply after day one. If the relationship decays quickly, a next-day-calibrated forecast
plausibly under- or mis-informs a 5-day-hold strategy's own risk parameters — a specific, disclosed candidate
explanation for why none of those three engineering attempts found a significant benefit, not previously
tested. `reports/variant_budget_log.jsonl` searched for "vix" combined with "5-day"/"cumulative"/"week": no
match. Genuinely untested.

**Mechanism**: if VIX reflects a genuine, currently-active assessment of near-term market uncertainty (not
merely a next-day-specific artifact), that assessment should plausibly remain informative — even if with
diminishing strength — across a full trading week, not just the single following session. **Named loser
(RESEARCH_RULES.md 0.6)**: participants sizing a multi-day position's own risk using only next-day volatility
expectations, when the position's own actual exposure window is materially longer.

**Data**: identical to XXXX — `data/external_macro/fred_vixcls.csv`, MNQ's own RTH OHLCV (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Predictor**: VIX close on day *t* (identical construction to XXXX), z-scored on the dev block's own
  mean/std (frozen, applied unchanged to validation).
- **Outcome**: the SUM of MNQ's own RTH range across the 5 MNQ trading days immediately following day *t*
  (days *t+1* through *t+5*, the next 5 available trading days in sequence — matching H_S's own 5-trading-day
  hold convention exactly). A window with fewer than 5 available trading days remaining in the sample is
  dropped.
- **Model**: single-predictor OLS, `cumulative_5d_range ~ const + vix_close_z`, fit separately on the dev block
  and validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: VIX coefficient must be **positive** (elevated VIX → larger cumulative 5-day forward range)
and **statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.**

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, and explicitly not itself a re-engineering
of H_S or Monday-RTH.** This is the final trial under the current 135-trial ceiling — deliberately chosen
because it directly investigates a specific, identifiable, previously-undisclosed gap in this session's own
already-completed engineering work (a horizon mismatch between the next-day-calibrated VIX model used and the
5-day hold it was applied within), rather than either a fresh speculative guess or a repeat of an
already-closed engineering variant. If SUPPORTED, this would motivate a genuinely new, horizon-matched future
engineering attempt on H_S (a distinct trial, requiring the owner's own fresh budget authorization, not
performed here). If NOT SUPPORTED, this would suggest VIX's own predictive power for MNQ is genuinely
short-lived, and the already-closed engineering trials' own null results were not simply an artifact of using
the wrong forecast horizon.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor, the 5-day cumulative outcome, the model,
and the two-gate decision rule are all frozen as of this document.
