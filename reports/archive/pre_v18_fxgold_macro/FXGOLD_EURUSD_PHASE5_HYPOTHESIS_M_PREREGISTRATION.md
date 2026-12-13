# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis M Pre-Registration: FOMC Decision-vs-Minutes Magnitude Comparison

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 13 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — direct cross-pair replication of USD/JPY-S

USD/JPY Hypothesis S (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_S_RESULTS.md`) tested whether the original FOMC
decision day shows a larger |2-day price reaction| than its own corresponding minutes-release day (computed as
decision + 21 days, the Fed's own modern 3-week release policy) — NOT SUPPORTED under the frozen rule, but
correctly signed in both blocks with a strengthening point estimate (dev p=0.0916, validation p=0.1620, larger
magnitude), mirroring the same shape already documented for USD/JPY Hypothesis P. **This hypothesis applies the
identical, pair-agnostic construction to EUR/USD** — FOMC events and their own communication schedule are US
Fed-specific, not pair-specific, so no sign-flip or mechanism re-derivation is needed (matching the precedent
already established for the FOMC meeting-tier and FOMC-vs-NFP families' own cross-pair replications).

**Mechanism**: identical to USD/JPY-S — a policy decision carries new information; the corresponding minutes
release, revealing deliberation behind an already-known decision, carries comparatively less.

**Data construction**: identical to USD/JPY-S — minutes-release dates computed as decision-date + 21 days
(§1/§2 of USD/JPY-S's own pre-registration for the full disclosure and spot-verification detail), dev block
restricted to 2011-2021.

**Sign, stated in advance**: **positive** — mean |2-day reaction| on the FOMC decision day minus mean |2-day
reaction| on the corresponding minutes-release day is greater than zero.

## 2. Construction — frozen, identical to USD/JPY-S except the FX pair

**Group A = FOMC decision days** (2011-01-01 onward): `|ln(close[d+2]) − ln(open[d])|` for EUR/USD. **Group B =
corresponding minutes-release days** (`d + 21 days`): identical formula. **Statistical tool**:
`block_bootstrap_difference`, `block_size=5`.

## 3. Sample period and split

Identical to USD/JPY-S: development block 2011-01-01 to 2021-12-31, validation block 2022-01-01 to 2024-12-31,
holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed positive (decision-day mean > minutes-day mean). Gate 2 (validation
block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_M_fomc_decision_vs_minutes_magnitude"`, phase 5, trial 13 of the declared 40.
Logged via `engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude comparison, NOT directional. No claim that EUR/USD's own result will match
USD/JPY-S's own (already NOT SUPPORTED, though a genuine near-miss) — each pair's own result stands on its own
evidence per RESEARCH_RULES.md 0.12.
