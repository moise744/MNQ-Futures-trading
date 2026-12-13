# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis H Pre-Registration: Extreme Single-Day Move Reversal

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 8 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate — the third and final leg of the extreme-move-reversal replication

Mirrors USD/JPY Hypothesis L (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_L_RESULTS.md`, NOT SUPPORTED — a
genuine but underpowered near-miss, r=−0.2503 at n=44) and EUR/USD Hypothesis H
(`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_H_RESULTS.md`, NOT SUPPORTED — a materially weaker effect than
USD/JPY's own at the identical sample size, r=−0.0745, plus a degenerate 2-day validation sample) exactly.
Reuses this track's own already-owned GBP/USD Dukascopy corpus, no new data pipeline needed. Generalizes from
the same Kathy Lien seed #69 currency-intervention playbook — see USD/JPY-L's own §1 for the full reasoning,
cross-referenced rather than restated.

**Explicitly pre-registered before seeing this pair's own result**: neither prior leg's own result is assumed
to predict GBP/USD's own outcome (RESEARCH_RULES.md 0.12's non-transfer principle) — USD/JPY showed a genuine
near-miss, EUR/USD showed a materially weaker effect; no consistent prior is drawn for GBP/USD from these two
differently-sized results.

## 2. Mechanism, named participant, and sign — identical to USD/JPY-L and EUR/USD-H

Identical to USD/JPY-L's own §2 — not restated. Sign: negative (an extreme day's own signed return correlates
negatively with the subsequent 5-day forward return, i.e. partial reversal).

## 3. Construction — frozen, identical template except the pair — a fresh threshold, not reused

`daily_ret[t] = ln(close[t]) − ln(close[t-1])`. **Threshold, frozen from GBP/USD's own development-block data
only** (the same 99th-percentile rule as USD/JPY-L and EUR/USD-H, recomputed fresh on this pair's own
distribution — not a value transplanted from either prior pair, per EUR/USD-H's own already-established
reasoning for why this is the correct generalization). `fwd_ret_5d[t] = ln(close[t+5]) − ln(close[t])`.

## 4. Sample period and split — identical to prior GBP/USD hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to USD/JPY-L and EUR/USD-H

Gate 1 (dev block): `block_bootstrap_correlation` between the extreme day's own signed return and its
`fwd_ret_5d`, α=0.05, one-tailed **negative**. Gate 2 (validation block): same construction, same dev-block-
frozen threshold, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1
first passes. **Disclosed in advance, per EUR/USD-H's own precedent**: the validation-block qualifying sample
may be very small (EUR/USD's own was only 2 days) — any resulting correlation coefficient computed from a
degenerate sample (e.g., n≤2) will be reported but explicitly flagged as uninterpretable rather than treated
as a genuine data point, decided here in advance, not after seeing the actual count.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_H_extreme_move_reversal"`, phase 5, trial 8 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Does not
claim to identify actual central-bank intervention events specifically (see USD/JPY-L's own §7).
