# XAU/USD Phase 5 — Hypothesis H8 Pre-Registration: Lagged USD-Strength Proxy vs. Gold Return

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate and data

Phase 1 candidate **#2** (USD/DXY inverse relationship), ranked #8 in the Phase 4 queue. **Source**: EUR/USD, same Dukascopy downloader (`instruments.py` confirms `EURUSD` support, `minute_candles_start=2003-05-05`). **Bid-only downloaded** (not bid+ask) — a stated, deliberate simplification: EURUSD here is used only as a signal input, not as a traded leg requiring its own cost model (gold, the actual instrument being "traded" in this test, already has full bid/ask from the primary corpus).

## 2. Mechanism, scope, and named loser (0.6) — a stated, deliberate limitation

Broad USD strength mechanically raises gold's price in other currencies, damping ex-US demand, and USD moves often reflect the same macro drivers (rate differentials, risk appetite) that independently affect gold — predicting a **negative** relationship between USD strength and gold returns. **Named loser**: cross-currency hedgers/arbitrageurs slow to reprice gold on a dollar catalyst.

**A single currency pair is not the full DXY basket** — EUR/USD is used as a single-pair proxy for broad dollar strength (EUR is the largest DXY component by weight, but this is still a real, stated approximation, not a claim to be measuring "the" dollar index). This is disclosed here rather than silently assumed away, consistent with 0.3's general data-construction transparency requirement.

**This test is explicitly a LEAD-LAG test, not a contemporaneous-correlation test** — a distinct, narrower, and more directly actionable question than "do USD and gold move together on the same day" (which this pre-registration does not claim to answer, and which would need a different test design). Specifically: does **yesterday's** USD-proxy move predict **today's** gold return? A genuinely zero result here would not rule out a strong same-day contemporaneous relationship — that is a different, unregistered question.

## 3. Construction — frozen, daily cadence (matching the candidate's own "intraday–multi-day" natural timeframe, 0.16)

1. `usd_proxy_change[t] = -(log(EURUSD_close[t]) - log(EURUSD_close[t-1]))` — daily, positive = USD strengthened that day (EUR fell against USD).
2. `gold_holding_return[t] = gold_close[t+1] - gold_close[t]` — the *next* day's gold return (bid-close-based), i.e., testing whether `usd_proxy_change[t]` (a lagged, already-known-by-end-of-day-`t` quantity) predicts day `t+1`'s gold move.
3. Both series resampled to daily closes from their respective canonical M1 corpora.

## 4. Sample period

**2008-01-01 → 2018-12-31** — daily cadence with a directional macro/execution-layer mechanism; applying the same liquidity-conscious restriction as the other minute/day-scale hypotheses in this track for consistency, though this candidate is less liquidity-sensitive in principle than H1/H4.

## 5. Statistical test and decision rule — directionally gated (H4/H6/H7 pattern)

**Gate 1**: `block_bootstrap_correlation(usd_proxy_change, gold_holding_return)`, block_size=5 (daily data — a slightly larger block than the monthly hypotheses' block_size=3, to absorb potential week-scale residual dependence), n_bootstrap=2000, seed=0. Decision requires **both** p<0.05 **and** the correlation being **negative** (USD strengthens → gold underperforms next day, the predicted direction). A significant positive correlation is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = -sign(usd_proxy_change[t])`, applied to `gold_holding_return[t]`. Mean tested against mean worst-case round-trip spread cost (gold's own entry/exit-day spread, same worst-case inflation factor as prior hypotheses).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H8_usd_proxy_lagged"`, phase 5, trial 8 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A contemporaneous (same-day) version of this test, a multi-currency DXY-style basket proxy, a different lag length, or a different sample period would each be a new, separately-logged variant.
