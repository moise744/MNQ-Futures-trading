# MNQ — Phase 5 — Hypothesis EEEEE Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the twenty-third hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 133 of 135 used before this trial, 2 remaining — 1 remaining after this one.

---

## 1. Mechanism and motivation

**A joint regression combining VIX's own LEVEL (Hypothesis XXXX's already-validated predictor) and VIX's own
day-over-day CHANGE — testing whether the rate-of-change/momentum component of implied volatility carries
independent forward-range information beyond the absolute level alone. Genuinely distinct from every prior
VIX trial this session.**

**Disclosed scope-check confirming novelty**: `H_XXXX` tested VIX's own **level** (validated, SUPPORTED).
`H_III_vix_spike_exhaustion_reversion_mnq` tested an acute VIX **spike** predicting next-day **return**
reversal (a directional claim on a different outcome variable, closed NOT SUPPORTED). No prior trial has
tested VIX's own ordinary day-over-day **change** as a predictor of forward **range**.
`reports/variant_budget_log.jsonl` searched for "vix" combined with "change"/"momentum": no genuine match.

**Mechanism**: VIX's own absolute level captures the market's current overall assessment of near-term risk —
but two days with an identical VIX level can arrive there very differently: one after a sharp recent rise
(fresh, still-unresolved uncertainty), another after a sharp recent fall (uncertainty already substantially
diffusing). If the *direction and magnitude* of VIX's own recent movement carries information the static level
alone does not — e.g., a still-rising VIX signaling continuing, unresolved stress more strongly than an
already-elevated-but-falling VIX — this should show up as an independently significant coefficient net of
level. **Named loser (RESEARCH_RULES.md 0.6)**: participants who treat two equal VIX levels as equivalent risk
signals regardless of which direction the index is currently moving.

**Data**: `data/external_macro/fred_vixcls.csv` (already owned, used in every VIX trial this session, RESEARCH_RULES.md
0.11), joined with MNQ's own already-computed daily RTH range.

## 2. Construction, fixed in advance

- **Predictors** (both z-scored on the dev block's own mean/std, frozen, applied unchanged to validation):
  - `vix_close_z`: VIX close on day *t* (identical to XXXX's own construction).
  - `vix_change_z`: `VIX[t] − VIX[t-1]` (the immediately preceding trading day's own change, not a longer
    window — the simplest, least-arbitrary construction).
- **Outcome**: MNQ's own RTH range on the next available trading day after day *t* (identical
  next-available-day lookup logic already established this session, reused directly).
- **Model**: joint OLS, `fwd_rth_range ~ const + vix_close_z + vix_change_z`, fit separately on the dev block
  and validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Primary claim under test: does VIX's own change carry independent information net of VIX's own level?**

**Gate 1 (dev)**: `vix_change_z`'s own coefficient, in the joint model, must be **positive** (a rising VIX
predicting a larger forward range, beyond what the level alone implies) and **statistically significant at
p<0.05**. `vix_close_z`'s own coefficient is reported alongside for transparency but is not itself gated — it
was already independently validated in Hypothesis XXXX.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. VIX-change's own coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.**

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** This is the final MNQ
variant-budget trial planned this session (1 remaining after this one) — deliberately chosen as a genuine
extension of the project's own single strongest, most-validated finding (VIX level, Hypothesis XXXX) rather
than a fresh, unrelated speculative construction, on the reasoning that sharpening an already-real, validated
signal is a better use of a now-scarce final trial than a low-prior speculative guess. All four possible honest
outcomes (change matters beyond level; level matters beyond change, i.e. this fails; both matter; neither
matters net of the other) are treated as equally legitimate results, reported exactly as they come out.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The two predictors, the outcome, the joint model, and the
two-gate decision rule (on VIX-change's own coefficient specifically) are all frozen as of this document.
