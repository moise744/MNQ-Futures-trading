# XAU/USD Phase 5 — Hypothesis H32 Pre-Registration: Intraday Silver-to-Gold Lead-Lag

**Track:** XAU/USD. **Phase:** 5 — reuses H20's proven cross-market intraday lead-lag construction
(USDJPY→gold), applied here to a genuinely different, more directly-linked pair: silver (XAG/USD) leading gold
(XAU/USD) within the precious-metals complex itself, rather than a cross-asset FX-carry mechanism. **Status:**
FROZEN before any result is seen (RESEARCH_RULES.md 0.20). Uses only already-owned Dukascopy XAG/USD data (already
compiled for H7) — no new acquisition. Tested during an owner-directed autonomous overnight hunting session
(2026-08-11/12), while the MNQ track's own budget sits exhausted — this uses XAU/USD's own separate,
non-exhausted budget (31/50 used before this trial).

## 1. Source, mechanism, and named loser

Gold and silver share substantial common exposure (real interest rates, USD strength, safe-haven demand), but
differ meaningfully in market structure: silver's futures/spot market is smaller, thinner, and historically
more dominated by faster-moving speculative and retail flow relative to gold's deeper, more institutionally-
dominated market (the basis for silver's well-known "high-beta gold" characterization). A common
market-microstructure prediction from this structural difference: whichever instrument's price discovery
process is faster at a given moment incorporates shared new information first, and the other, slower-adjusting
instrument catches up within a short lag — the same general information-transmission mechanism type as H20
(cross-market intraday lead-lag), tested here within the metals complex itself rather than across a currency
pair, and predicting simple co-movement continuation (not a reversal) since gold and silver are not naturally
opposed the way risk-off JPY flows and gold can be.

**Named loser**: participants trading gold who do not monitor silver's own concurrent price action, and are
therefore slower to react to genuinely shared information that silver's own market has already started to
price in.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Cross-market information-transmission mechanism, naturally operating at short intraday horizons (minutes) —
matching H20's own already-established, mechanism-appropriate horizon choice for this exact class of test.
Already-owned 1-minute Dukascopy XAG/USD data (compiled for H7), no new data required.

## 3. Signal definition — fixed before any result is computed, reusing H20's exact proven construction

**Data**: `engine.xauusd_corpus.load_range` (gold) + the existing `load_silver_range` helper
(`scripts/xauusd_phase5_h7_gold_silver_ratio.py`, already-compiled XAGUSD Parquet), 2008-01-01 to 2018-12-31
(matching H7's and H20's own established convention), aligned on common 1-minute timestamps.

`silver_return[t] = silver_close[t] - silver_close[t-1]`
`gold_fwd[t, k] = gold_close[t+k] - gold_close[t]`, for k ∈ {1, 5, 15} minutes, **primary k = 5** (identical to
H20's own primary horizon choice, not re-selected).

## 4. Statistical test and decision rule — sign-gated for CONTINUATION (co-movement), not reversal

**Gate 1 (primary, k=5min)**: `block_bootstrap_correlation(silver_return, gold_fwd_5min, block_size=10,
n_bootstrap=2000, seed=0)`. The mechanism predicts **positive** co-movement continuation (silver's own recent
move predicts gold's near-term move in the SAME direction) — the opposite sign convention from H20 (which
tested a risk-off reversal mechanism specific to JPY carry unwinds). Decision requires **both** p<0.05 **and**
a positive correlation.

**Gate 2** (only if Gate 1 passes, identical construction to H20): implied trading rule at the primary k=5min
horizon — go with silver's own just-realized direction, measure gold's 5-minute-forward return, vs. mean
worst-case round-trip spread cost (`round_trip_spread_cost_points`, `WORST_CASE_INFLATION=1.0`).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory**, against the full cumulative trial population (32 trials once logged).

## 5. Variant-budget logging

`hypothesis_id="XAU_H32_silver_gold_intraday_leadlag"`, phase 5, trial 32 of the declared 50 — 18 remain after
this one.

## 6. What would make this a new hypothesis rather than a variant (0.19)

Testing the reverse direction (gold leading silver), a different horizon set, or extending to platinum/
palladium (data not currently owned) would each be a new, separately-justified variant — not pursued here
without a fresh, independent reason.
