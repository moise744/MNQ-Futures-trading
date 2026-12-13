# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis K Pre-Registration: Monday Day-of-Week Effect

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 11 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — direct cross-pair replication of USD/JPY-Q

USD/JPY Hypothesis Q (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_Q_RESULTS.md`) tested whether Monday's own mean
daily return differs (negatively) from the mean of Tuesday-Friday — NOT SUPPORTED, a within-hypothesis sign
flip (dev correctly signed but not significant, p=0.1736; validation wrong-signed, itself a near-miss,
p=0.0612). **This hypothesis applies the identical construction to EUR/USD**, an uncomplicated, pair-agnostic
replication (the classic academic "Monday effect"/"weekend effect" literature spans multiple markets including
FX generally, not one pair specifically, so no sign-flip or mechanism re-derivation is needed for a different
FX pair).

**Mechanism**: identical to USD/JPY-Q — negative information plausibly accumulates disproportionately over the
weekend and is priced in around Monday's open; thin weekend/early-Monday liquidity may amplify whatever
directional pressure exists at the reopen. Disclosed honestly, matching USD/JPY-Q's own §1: this is one of
several competing, unresolved explanations in the academic literature, and the specific "Monday sells off,
Tuesday rallies" observation in this project's own Kathy Lien source corpus was made in an equity-index
context, not FX — tested fresh on EUR/USD, not assumed to transfer from either the equity-context source
material or from USD/JPY-Q's own (already NOT SUPPORTED) result.

**Sign, stated in advance**: **negative** — mean Monday daily return is lower than the mean daily return of
Tuesday through Friday.

## 2. Construction — frozen, identical to USD/JPY-Q except the FX pair

For every trading day `t`, `daily_ret[t] = ln(close[t]) − ln(close[t-1])`. **Group A = Monday returns.**
**Group B = Tuesday-Friday returns.** **Statistical tool**: `block_bootstrap_difference`, `block_size=5`.

## 3. Sample period and split

Identical to USD/JPY-Q: dev 2008-2021, validation 2022-2024, holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed negative (Monday mean < Tue-Fri mean). Gate 2 (validation block): same
construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only, and, given the weaker
  a priori mechanism certainty disclosed in §1, would warrant the same explicit "statistically real but less
  mechanism-grounded" framing this track already applies to comparable calendar findings).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_K_monday_day_of_week"`, phase 5, trial 11 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), not directional trading strategy. No claim that EUR/USD's own result will match USD/JPY-Q's
own (already NOT SUPPORTED) — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12.
