# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis L Pre-Registration: Monday-to-Tuesday Reversal ("Turnaround Tuesday")

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 12 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — direct cross-pair replication of USD/JPY-R, this track's own strongest calendar-family lead

USD/JPY Hypothesis R (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_R_RESULTS.md`) tested whether Monday's own
daily return and the immediately following Tuesday's own daily return are negatively correlated (a
mean-reversion "Turnaround Tuesday" pattern, Kathy Lien seed #85) — NOT SUPPORTED under the frozen two-gate
rule, but the most internally consistent calendar-family result in this track to date: correctly signed in
**both** the development block (r=−0.0865, p=0.0840) and validation block (r=−0.1166, p=0.2050, a larger
magnitude than dev), the first calendar hypothesis where both blocks land on the same side of zero. **This
hypothesis applies the identical, pair-agnostic construction to EUR/USD** — a direct, uncomplicated
replication (the classic weekend-effect/reversal literature is not pair-specific), explicitly to test
generalization and, if the sign holds, to build corroborating statistical power for this specific candidate
(RESEARCH_RULES.md 0.7 — testing on a genuinely independent pair's own data, not re-examining USD/JPY-R's own
already-seen result).

**Mechanism**: identical to USD/JPY-R — a Monday selloff (or rally) is followed by partial profit-taking or
short-covering into Tuesday, producing mean reversion. Disclosed honestly, matching USD/JPY-R's own §1: the
seed's own source material made this observation in an equity-index context, not FX — tested fresh on EUR/USD.

**Sign, stated in advance**: **negative correlation** — Monday's own daily return and the immediately following
Tuesday's own daily return are negatively correlated.

## 2. Construction — frozen, identical to USD/JPY-R except the FX pair

For each week, pair Monday's own daily return with the immediately following (positionally adjacent) Tuesday's
own daily return, excluding weeks where a holiday breaks the adjacency (identical method to USD/JPY-R's own
§2). **Statistical tool**: `block_bootstrap_correlation`, `block_size=5`.

## 3. Sample period and split

Identical to USD/JPY-R: dev 2008-2021, validation 2022-2024, holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed negative (r < 0). Gate 2 (validation block): same construction, run and
reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_L_turnaround_tuesday_reversal"`, phase 5, trial 12 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), not a directional trading strategy. No claim that EUR/USD's own result will match
USD/JPY-R's own (already NOT SUPPORTED, though a genuine near-miss) — each pair's own result stands on its own
evidence per RESEARCH_RULES.md 0.12, despite the identical construction and shared motivation.
