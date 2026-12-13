# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis T Pre-Registration: Turn-of-Month Effect

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 20 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the turn-of-month replication

USD/JPY Hypothesis M tested this day-of-month-*position* calendar effect (genuinely distinct from the
already-closed month-*identity* seasonality family, Hypotheses E/S/T) and found a clean null with a
within-hypothesis sign flip — dev correctly signed but weak (p=0.1680), validation wrong-signed, a near-miss
(p=0.1492). EUR/USD Hypothesis T tested the same construction and found a clean null with the *opposite*
within-hypothesis sign flip — dev wrong-signed and flat (p=0.6740), validation correctly signed but flat
(p=0.4428). **GBP/USD has never been tested for this effect.** This hypothesis completes the replication
across all three pairs, closing the last of the two gaps a fresh session-wide re-audit surfaced after every
previously-known gap had already been closed.

## 2. Mechanism, named participant, and sign — identical disclosed standard to both prior legs

**Mechanism**: month-end and month-start trading days see disproportionate cross-border capital flow activity
(pension/index-fund rebalancing, corporate month-end USD funding/repatriation, custodial/settlement flows
concentrating around this window). **Disclosed honestly, matching both prior legs' own §2**: no single crisp,
universally-agreed directional theory exists for which way this pushes any specific FX pair — the academic
turn-of-month literature is strongest and most consistent for equity-index returns, not FX.

**Named participant**: a diffuse, macro-level flow rather than a single identifiable counterparty — the same
disclosed limitation already present in both prior legs.

**Sign, stated in advance**: **negative** — matching EUR/USD Hypothesis T's own sign (no additional flip
between pairs sharing the same quoting convention). GBP/USD, like EUR/USD, is quoted USD-per-GBP, the inverse
convention from USD/JPY's own JPY-per-USD.

## 3. Construction — frozen, identical to USD/JPY-M and EUR/USD-T except the FX pair

For every trading day `t` in the development block, compute `daily_ret[t] = ln(close[t]) − ln(close[t−1])`.
**Turn-of-month definition** (identical, standard convention): the **last trading day of the calendar month**
plus the **first three trading days of the following calendar month** — a 4-day window. **Group A =
turn-of-month days**, **Group B = all other ("mid-month") days**. **Statistical tool**:
`block_bootstrap_difference`, `block_size=5` for both groups.

## 4. Sample period and split — identical to both prior legs and every prior GBP/USD hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-present,
reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed negative (turn-of-month mean < mid-month
mean). Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive
only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_T_turn_of_month"`, phase 5, trial 20 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No single specific named participant is asserted with certainty (§2). No claim that
GBP/USD's own result will match either prior leg's own outcome (USD/JPY-M and EUR/USD-T show opposite
within-hypothesis sign flips from each other) — each pair's own result stands on its own evidence per RESEARCH_RULES.md
0.12.
