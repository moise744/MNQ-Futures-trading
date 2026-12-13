# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis K Pre-Registration: Monday Day-of-Week Effect

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 11 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — third and final leg of the Monday-effect replication with USD/JPY-Q and EUR/USD-K

USD/JPY Hypothesis Q (NOT SUPPORTED, a noisy within-hypothesis sign-flip) and EUR/USD Hypothesis K (NOT
SUPPORTED, an essentially exact-zero clean null) both tested whether Monday's own mean daily return differs
(negatively) from the mean of Tuesday-Friday, motivated by the classic academic "Monday effect"/"weekend
effect" literature and the Kathy Lien corpus's own (equity-context) "Monday sells off, Tuesday rallies"
observation. **This hypothesis completes the three-pair picture**, testing GBP/USD's own version of the
identical, pair-agnostic construction.

**Mechanism**: identical to USD/JPY-Q and EUR/USD-K — weekend information accumulation and/or thin
early-week liquidity, disclosed honestly (§1 of the prior two legs) as one of several unresolved competing
explanations in the literature, not established with certainty.

**Sign, stated in advance**: **negative** — mean Monday daily return is lower than the mean daily return of
Tuesday through Friday.

## 2. Construction — frozen, identical to USD/JPY-Q and EUR/USD-K except the FX pair

For every trading day `t`, `daily_ret[t] = ln(close[t]) − ln(close[t-1])`. **Group A = Monday returns.**
**Group B = Tuesday-Friday returns.** **Statistical tool**: `block_bootstrap_difference`, `block_size=5`.

## 3. Sample period and split

Identical to the prior two legs: dev 2008-2021, validation 2022-2024, holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed negative (Monday mean < Tue-Fri mean). Gate 2 (validation block): same
construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_K_monday_day_of_week"`, phase 5, trial 11 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), not a directional trading strategy. No claim that GBP/USD's own result will match either
prior pair's own — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12, despite the identical,
pair-agnostic construction and both prior legs already being NOT SUPPORTED.
