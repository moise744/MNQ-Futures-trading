# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis LL Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7).
**Trial:** 38th of EUR/USD's declared 40-trial variant budget (37/40 used before this trial; 3 remaining after).

---

## 1. Mechanism and motivation

**Monthly own-return time-series momentum**: a currency pair's own prior calendar month's return predicts the direction of its own forward monthly return. This is a genuinely distinct construction from the already-closed GBP/USD Hypothesis KK (weekly own-return momentum, NOT SUPPORTED — wrong-signed on both gates), not a re-test of it (RESEARCH_RULES.md 0.22) — the horizon is materially different, and the two are explicitly named as distinct constructions in this track's own consolidated synthesis document precisely because the academic time-series-momentum literature (Moskowitz, Ooi & Pedersen, 2012, and the broader subsequent literature across asset classes including currencies) most commonly documents this effect at monthly-to-quarterly formation/holding horizons, not weekly ones. Weekly FX returns are, separately, well-documented in the literature to often show short-horizon *reversal* (bid-ask bounce, dealer-inventory effects) rather than momentum — exactly the pattern KK's own wrong-signed result was consistent with. This hypothesis tests whether the horizon mismatch, not the underlying momentum concept, explains KK's own failure.

**Named loser (RESEARCH_RULES.md 0.6)**: slow-reacting participants who under-react to genuine, monthly-scale information flow (macro data, central-bank guidance, positioning shifts) are systematically on the other side of a trend that continues once established at this coarser horizon — the same mechanism story underlying the broader cross-asset time-series-momentum literature, applied fresh to EUR/USD (RESEARCH_RULES.md 0.12's non-transfer principle: this is a new test, not an inherited result from any other market or timeframe).

**This is the first test of this specific construction on any pair in this track** — chosen for EUR/USD first per this track's own established convention (USD/JPY, now exhausted, was the prior default first-test pair; EUR/USD is the natural next default).

## 2. Construction, fixed in advance

- **Data**: EUR/USD 1-minute Dukascopy corpus, resampled to monthly bars (calendar-month close-to-close), no new data needed (RESEARCH_RULES.md 0.11).
- **Predictor**: `month_ret[t]` = log return of the prior completed calendar month (close-to-close).
- **Target**: `fwd_ret[t]` = log return of the current (forward) calendar month.
- **Test**: Pearson correlation (`scipy.stats.pearsonr`), matching the already-established convention for this track's own within-instrument momentum test (KK).
- **Predicted sign**: positive (continuation/momentum).
- **Splits**: this track's own standard dev (2008-01-01 to 2021-12-31) / validation (2022-01-01 to 2024-12-31) two-gate design. The 2025-present window is **not** this test's own concern — it is XAU/USD-and-FX-track-wide reserved territory, but note explicitly: **this track's own one-shot holdout has already been permanently spent** (on Hypothesis I's Stage 2 Variant C execution design, 2026-08-23) — this hypothesis's own validation block (2022-2024) is the final out-of-sample check available to it; there is no further reserved window to fall back on for this or any future FX & XAU/USD hypothesis.

## 3. Decision rule

**Gate 1 (development block)**: PASS requires both `p < 0.05` and correctly signed (positive). If Gate 1 fails, the hypothesis is NOT SUPPORTED regardless of Gate 2 (Gate 2 still reported for transparency, per this track's own standard convention).

**Gate 2 (validation block)**: PASS requires both `p < 0.05` and correctly signed (positive). Both gates must independently pass for the hypothesis to be SUPPORTED.

## 4. What would change this pre-registration (nothing, once results are seen — RESEARCH_RULES.md 0.7)

The predictor construction, target construction, test statistic, predicted sign, and split boundaries are all frozen as of this document. No parameter (lookback window, target horizon, or test method) will be adjusted after seeing either gate's own result.
