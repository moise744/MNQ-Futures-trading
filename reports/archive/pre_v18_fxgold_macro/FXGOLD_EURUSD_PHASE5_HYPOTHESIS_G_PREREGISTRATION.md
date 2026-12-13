# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis G Pre-Registration: XAU/USD (Gold) Prior-Day Return as a Leading Indicator via a Shared Dollar-Weakness/Risk-Sentiment Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 7 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY-K

Mirrors USD/JPY Hypothesis K's own design exactly (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_K_RESULTS.md`, NOT
SUPPORTED — a clean, internally consistent null, correctly signed on every horizon in both gates but no
near-miss, no sign flip). Reuses this track's own already-owned, already-verified XAU/USD Dukascopy corpus, no
new data pipeline needed. Deliberately tests the same LAGGED relationship (gold's prior-day return predicting
the FX pair's own forward return), not the largely mechanical same-day co-movement — see USD/JPY-K's own §1
for the full reasoning, cross-referenced rather than restated.

**Explicitly pre-registered before seeing this pair's own result**: USD/JPY-K's own clean-null result is not
assumed to predict EUR/USD's own outcome (RESEARCH_RULES.md 0.12's non-transfer principle) — the two pairs have
different quoting conventions relative to gold's own USD-denominated pricing (worked through explicitly in §2
below) and, per this track's own recently-completed FOMC meeting-tier work, have already shown genuinely
different behavior on other mechanisms during comparable periods, so no strong prior is drawn either way.

## 2. Mechanism, named participant, and sign — sign flipped for EUR/USD's own quoting convention

**Mechanism**: identical to USD/JPY-K's own §2 — gold serves as a leading, liquid proxy for a broad
dollar-weakness/risk-off theme; if genuinely underway, the same broad capital-flow dynamics should continue
expressing themselves the following day. **EUR/USD is quoted as US dollars per euro** (the same convention as
every other EUR/USD hypothesis in this track, the inverse of USD/JPY's yen-per-dollar convention) — so dollar
weakness (gold strength) implies EUR/USD **appreciation**, the opposite sign from USD/JPY-K's own prediction,
not a different underlying claim.

**Named participant**: identical to USD/JPY-K's own — the same broad macro/momentum-following capital-
allocation participant who does not fully reprice a cross-asset dollar-weakness theme within a single trading
day.

**Sign, stated in advance**: **positive** — gold's positive return on day `t` predicts EUR/USD's positive
return (dollar weakening further) on day `t+1`.

## 3. Construction — frozen, identical template to USD/JPY-K except the pair and sign

`gold_ret[t] = ln(XAUUSD_close[t]) − ln(XAUUSD_close[t-1])` (from `engine/xauusd_corpus.py`, reused unmodified).
`fwd_return[t+1] = ln(EURUSD_close[t+1]) − ln(EURUSD_close[t])`. One-day lag, identical no-lookahead reasoning.

## 4. Sample period and split — identical to prior EUR/USD hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to USD/JPY-K, sign flipped

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_G_gold_leadlag_risk_sentiment"`, phase 5, trial 7 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Does not
test contemporaneous (same-day) gold/EUR-USD co-movement, only the lagged, forecasting-relevant relationship.
