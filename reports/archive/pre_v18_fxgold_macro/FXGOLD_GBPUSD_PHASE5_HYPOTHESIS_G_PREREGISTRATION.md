# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis G Pre-Registration: XAU/USD (Gold) Prior-Day Return as a Leading Indicator via a Shared Dollar-Weakness/Risk-Sentiment Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 7 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate — the third and final leg of the gold lead-lag replication

Mirrors USD/JPY Hypothesis K (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_K_RESULTS.md`, NOT SUPPORTED — a clean,
internally consistent null across every horizon in both gates) and EUR/USD Hypothesis G
(`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_G_RESULTS.md`, NOT SUPPORTED on its primary horizon, but with a
genuine unregistered 5-day observation, disclosed not chased) exactly. Reuses this track's own already-owned,
already-verified XAU/USD Dukascopy corpus, no new data pipeline needed.

**Explicitly pre-registered before seeing this pair's own result**: neither prior leg's own result is assumed
to predict GBP/USD's own outcome (RESEARCH_RULES.md 0.12's non-transfer principle) — USD/JPY showed a uniformly clean
null, EUR/USD showed a mixed picture with a genuine but unregistered secondary-horizon signal; no consistent
prior is drawn for GBP/USD from these two, differently-shaped results.

## 2. Mechanism, named participant, and sign — sign matches EUR/USD-G's own convention

Identical mechanism to USD/JPY-K's and EUR/USD-G's own §2 — not restated. **GBP/USD shares EUR/USD's own
USD-per-GBP quoting convention** (the inverse of USD/JPY's) — so dollar weakness (gold strength) implies GBP/USD
**appreciation**.

**Sign, stated in advance**: **positive** — gold's positive return on day `t` predicts GBP/USD's positive
return on day `t+1`.

## 3. Construction — frozen, identical template to USD/JPY-K and EUR/USD-G except the pair

`gold_ret[t] = ln(XAUUSD_close[t]) − ln(XAUUSD_close[t-1])` (from `engine/xauusd_corpus.py`, reused unmodified).
`fwd_return[t+1] = ln(GBPUSD_close[t+1]) − ln(GBPUSD_close[t])`. One-day lag, identical no-lookahead reasoning.

## 4. Sample period and split — identical to prior GBP/USD hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to USD/JPY-K and EUR/USD-G

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes. **Per EUR/USD-G's own precedent, any secondary-horizon (5d/10d) result
that happens to independently clear significance will be disclosed explicitly but will NOT change this
hypothesis's own primary-horizon disposition, and will NOT be used to justify re-specifying this same
hypothesis in this same round** (RESEARCH_RULES.md 0.7) — stated here in advance, not decided after seeing results.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_G_gold_leadlag_risk_sentiment"`, phase 5, trial 7 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Does not
test contemporaneous (same-day) gold/GBP-USD co-movement, only the lagged, forecasting-relevant relationship.
