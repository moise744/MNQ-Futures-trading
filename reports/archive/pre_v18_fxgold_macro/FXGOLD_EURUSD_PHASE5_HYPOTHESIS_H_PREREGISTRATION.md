# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis H Pre-Registration: Extreme Single-Day Move Reversal

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 8 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY-L

Mirrors USD/JPY Hypothesis L's own design exactly (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_L_RESULTS.md`, NOT
SUPPORTED — a genuine but underpowered near-miss on the development block, r=−0.2503 at n=44, wrong-signed and
uninformative on a 7-day validation sample). Reuses this track's own already-owned EUR/USD Dukascopy corpus, no
new data pipeline needed. Generalizes from the same Kathy Lien seed #69 currency-intervention playbook — see
USD/JPY-L's own §1 for the full reasoning, cross-referenced rather than restated.

**Explicitly pre-registered before seeing this pair's own result**: USD/JPY-L's own near-miss result is not
assumed to predict EUR/USD's own outcome (RESEARCH_RULES.md 0.12's non-transfer principle) — EUR/USD is a structurally
different pair (deeper liquidity, a different dominant participant base, per this track's own already-disclosed
COT-positioning cross-pair comparison) and extreme-day frequency/magnitude may differ meaningfully from
USD/JPY's own.

## 2. Mechanism, named participant, and sign — identical to USD/JPY-L

Identical to USD/JPY-L's own §2 — not restated. Sign: negative (an extreme day's own signed return correlates
negatively with the subsequent 5-day forward return, i.e. partial reversal).

## 3. Construction — frozen, identical template to USD/JPY-L except the pair — a fresh threshold, not reused

`daily_ret[t] = ln(close[t]) − ln(close[t-1])`. **Threshold, frozen from EUR/USD's own development-block data
only** (not USD/JPY's own frozen threshold value — each pair's own price-move distribution is different, so
reusing USD/JPY's absolute-return cutoff would be an arbitrary, unjustified transplant; recomputing the same
*percentile rule* — 99th percentile of |daily_ret| — on this pair's own data is the correct generalization of
USD/JPY-L's own construction, not a different rule). `fwd_ret_5d[t] = ln(close[t+5]) − ln(close[t])`.

## 4. Sample period and split — identical to prior EUR/USD hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to USD/JPY-L

Gate 1 (dev block): `block_bootstrap_correlation` between the extreme day's own signed return and its
`fwd_ret_5d`, α=0.05, one-tailed **negative**. Gate 2 (validation block): same construction, same dev-block-
frozen threshold, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1
first passes. **Disclosed in advance, per USD/JPY-L's own precedent**: qualifying days are rare by
construction (~1% of trading days), so both gates' own sample sizes will likely be modest — any result will be
reported and discussed with this power limitation explicit, not glossed over.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_H_extreme_move_reversal"`, phase 5, trial 8 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Does not
claim to identify actual central-bank intervention events specifically (see USD/JPY-L's own §7).
