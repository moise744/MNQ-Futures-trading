# Phase 5 — Hypothesis II: Mechanism Development + Pre-Registration
## Cross-Asset Correlation Regime Conditions MNQ Momentum, Extended — 5-Asset Basket Follow-Up to Hypothesis DD

**Status: pre-registered BEFORE the extended basket's own effect on the result has been computed** — the exact
new basket composition is frozen first, matching the discipline just applied to GG→HH. Seventh new MNQ
hypothesis under the v17.4-raised 75-trial budget, a self-directed robustness check (not owner-requested this
specific time, but a direct extension of the "check whether a near-miss survives a natural broadening" logic
the owner's own GG→HH direction just validated as valuable) on `PHASE5_HYPOTHESIS_DD_RESULTS.md` (n=73, high-
regime mean+77.14pt, p=0.2024 — not itself as strong a near-miss as GG's own p=0.075, but the one candidate in
this continuation whose own internal structure — a clean sign-split between high- and low-correlation regimes —
looked the most mechanism-consistent, and which happens to be naturally extensible using data already owned).

## 0. Why this is a new, separately-logged variant, not a re-run of DD

RESEARCH_RULES.md 0.19: extending the correlation basket's own composition is a conceptual change, not a free parameter
tweak, and is logged as its own variant. **Not a post-hoc rescue**: SPY and QQQE's own data
(`data/spy/spy_daily_2020_2023.csv`, `data/qqqe/qqqe_daily_2020_2023.csv`) were already in this project before
this session, but the specific test of "does adding them to the basket change DD's result" has not been run or
looked at before this pre-registration was written.

## 1. Mechanism — unchanged from DD

See `PHASE5_HYPOTHESIS_DD_PREREGISTRATION.md` §1 in full (systemic/macro-driven co-movement regime conditions
whether MNQ's own momentum continues). Not restated here.

## 2. What changes from DD — the basket composition only

**Basket, frozen now**: the original three (SMH, N225, GDAXI) **plus SPY and QQQE** — the two most obvious
broad-US-equity-market proxies already owned by this project (SPY: the general US equity market; QQQE:
equal-weight NDX-100, a natural, direct complement to MNQ's own cap-weighted NDX-100 exposure) — a deliberate,
bounded extension to "the most obviously relevant already-owned proxies," not an open-ended search through
every available series looking for whichever combination preserves significance. Equal-weighted average of all
five assets' own daily returns, replacing the three-asset average — otherwise **identical** to DD: 20-day
rolling correlation window, 5-day momentum/target horizon, median regime split, non-overlapping 5-day sampling,
`block_bootstrap_mean` (block_size=1, n_bootstrap=5000, seed=0), materiality floor 2.0 points, alpha 0.05,
primary test on the high-correlation-regime subset only.

## 3. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0` on the high-correlation-regime
subset, 5-asset basket. **NOT SUPPORTED** otherwise. No asset, window, or threshold altered after results are
seen.

## 4. Variant budget

Seventh trial under the v17.4-raised 75-trial ceiling (59/75 used before this trial, 16 remaining). Logged as
`hypothesis_id="H_II_correlation_regime_momentum_extended"`, phase 5, once results are computed.
