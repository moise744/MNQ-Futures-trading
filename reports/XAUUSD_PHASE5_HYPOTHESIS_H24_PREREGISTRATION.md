# XAU/USD Phase 5 — Hypothesis H24 Pre-Registration: Lagged Crude Oil → Gold (Inflation-Hedge Channel)

**Track:** XAU/USD. **Phase:** 5 — sourced from a genuine fresh discovery effort this round (a WebSearch literature pass over academic gold-market research, per RESEARCH_RULES.md 0.15's explicit "academic research" sourcing category), not from re-mining the existing repo corpus and not manufactured to fill the trial budget. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Source and why this candidate

A fresh discovery pass (WebSearch, academic literature on gold-market anomalies) surfaced a genuinely new, well-documented, mechanism-grounded relationship not yet tested in this track: crude oil and gold prices. Multiple independent academic sources (cointegration/causality studies, nonlinear Granger-causality tests, regime-switching copula models) document a real transmission channel — none of this track's 23 prior hypotheses touched energy markets at all. Citations (WebSearch, this session): ScienceDirect (gold-oil dependence dynamics and geopolitical risk, Markov-switching copula), ScienceDirect (nonlinear relation between crude oil and gold), a CEEP/BIT working paper on crude oil-gold cointegration/causality/price discovery, and a PMC article on gold's protective role during oil-price volatility (COVID-19 period). These are rank-4/3 sources by RESEARCH_RULES.md 0.12 (established quantitative/academic research), a stronger evidentiary starting point than this track's typical rank-6 practitioner sources, though still only a *reasonable hypothesis* (§6, claim-type 4) until tested on this project's own XAU/USD data.

## 2. Mechanism, named loser, and sign — directionally predicted, sign-gated AND lagged from the start (applying both the H4 and H19 lessons)

**Inflation-hedge transmission channel** (the literature's own most consistently cited mechanism): rising oil prices raise production costs and inflation expectations in oil-importing economies; gold, as a widely-used inflation hedge, sees increased demand as investors reprice inflation risk — predicting a **positive** relationship between oil returns and subsequent gold returns. A secondary, complementary channel the literature also cites: both are USD-denominated commodities, so broad dollar depreciation lifts both together (a channel this track has already tested in isolation via H8/H19/H20 and found weak-to-negligible, worth remembering as context, not assumed to explain this result either way). **Named loser**: participants who do not immediately reprice gold's inflation-hedge demand following an oil-driven inflation signal, repricing with a lag.

**Applying the H19 lesson from the start**: this test uses **yesterday's** WTI return to predict **today's** gold return — a genuinely lagged, tradeable construction, not a contemporaneous same-day correlation (which the literature itself notes is often bidirectional/simultaneous, exactly the trap H19 exposed). **Applying the H4 lesson from the start**: Gate 1 requires both significance and the predicted positive sign.

## 3. Data

FRED `DCOILWTICO` (WTI crude oil spot price), same free, no-API-key endpoint already used for Treasury yields and VIX (`scripts/download_fred_treasury_yields.py`, extended this round). Starts 1986, fully covers the sample.

## 4. Construction — frozen, no parameter search

1. `oil_return[t] = DCOILWTICO[t] - DCOILWTICO[t-1]` (daily, forward-filled across rare missing business days).
2. `gold_return[t] = gold_close[t] - gold_close[t-1]` (bid-close-based daily return).
3. `oil_return_lag1[t] = oil_return[t-1]` — the lagged (already-known-by-decision-time) predictor.
4. Sample period: **2008-01-01 → 2018-12-31**, same liquidity-conscious restriction as this track's other daily hypotheses.

## 5. Statistical test and decision rule — sign-gated, properly lagged

**Gate 1 (primary)**: `block_bootstrap_correlation(oil_return_lag1, gold_return)`, block_size=5, n_bootstrap=2000, seed=0. Decision requires **both** p<0.05 **and** the correlation being **positive**. A significant negative correlation is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = sign(oil_return_lag1[t])`, applied to `gold_return[t]`. Mean tested against mean worst-case round-trip spread cost (gold's own entry/exit-day spread, same construction as prior daily hypotheses).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory as part of this hypothesis's own results report**, per the standing requirement — the properly signed strategy return will be logged and checked against the full trial population immediately, regardless of outcome.

## 6. Variant-budget logging

`hypothesis_id="XAU_H24_lagged_oil_gold_inflation_hedge"`, phase 5, trial 24 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A contemporaneous (rather than lagged) version, an asymmetric positive-shock-only construction (the literature's own noted nonlinearity — positive oil shocks having larger effects than negative ones), or a different lag length would each be a new, separately-logged variant.
