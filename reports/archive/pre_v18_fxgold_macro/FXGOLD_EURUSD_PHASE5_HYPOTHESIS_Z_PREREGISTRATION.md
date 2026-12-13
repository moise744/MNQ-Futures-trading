# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis Z Pre-Registration: AAII Weekly Retail Sentiment (Contrarian Risk-Unwind Channel)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 26 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a direct cross-pair replication of USD/JPY Hypothesis Z

USD/JPY Hypothesis Z tested the AAII weekly Bull-Bear Spread survey (a genuinely new data type for this
track — self-reported retail-investor sentiment, distinct from VIX and CFTC COT) as a contrarian risk-unwind
predictor and found a decisively significant WRONG-signed development-block result (r=+0.0807, p=0.0294),
replicating the exact directional pattern already found by Hypothesis C (VIX). This hypothesis replicates that
identical construction on EUR/USD — directly motivated by this session's own newer finding (Hypothesis Y, the
OLS decomposition): EUR/USD has repeatedly behaved differently from USD/JPY this session (a stable, dollar-
dominance-consistent residual on the VIX decomposition, versus USD/JPY's own cross-block instability) — so
whether EUR/USD's own AAII relationship also diverges from USD/JPY's own wrong-signed pattern is a genuinely
informative, well-motivated question, not merely a rote coverage-gap fill.

Sourced from the same seed and data source as USD/JPY-Z (`data/aaii_sentiment/sentiment_raw.xls`, reused
parsing logic, RESEARCH_RULES.md 0.11). Per RESEARCH_RULES.md 0.12/0.15, rank-6 only, tested fresh on this project's own
independently-verified EUR/USD data — USD/JPY-Z's own result is never assumed to transfer.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical to USD/JPY-Z — excess US retail equity bullishness read as a crowded, complacent
"risk-on" positioning extreme; an unwind of that complacency is expected to be accompanied by a broad flight-
to-quality flow. For EUR/USD, the classic "EUR is a risk currency" framing predicts a NEGATIVE sign (EUR/USD
falls when the AAII spread signals excess bullishness and a subsequent risk-off unwind occurs) — the same
directional logic already tested via VIX (EUR/USD Hypothesis C) and now further informed by Hypothesis Y's own
finding that EUR/USD does *not* show an independent risk-currency effect once the broad dollar move is
controlled for.

**Named participant**: unchanged from USD/JPY-Z — a weaker, less institutionally-grounded "named loser" than a
futures-positioning or order-flow candidate, disclosed explicitly.

**Sign, stated in advance**: **negative** — matching EUR/USD-C's own convention (EUR/USD falls on excess
bullishness/risk-unwind), the mirror-opposite of USD/JPY-Z's own positive-quoting-convention prediction.

## 3. Construction — frozen, identical to USD/JPY-Z except for the underlying pair

Reuses USD/JPY-Z's own already-verified `load_aaii()` parsing logic (RESEARCH_RULES.md 0.11). For each AAII report
date `t`: EUR/USD daily close on or immediately before date `t` (`close_entry`), and the close 5 trading days
later (`close_exit`). `fwd_ret = ln(close_exit) − ln(close_entry)`. Predictor: `bull_bear_spread[t]` (raw
reported value, no transformation — identical to USD/JPY-Z's own construction).

**Statistical tool**: Pearson correlation between `bull_bear_spread[t]` and `fwd_ret[t]` — identical to
USD/JPY-Z's own construction, reused deliberately (RESEARCH_RULES.md 0.11).

## 4. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed negative. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_Z_aaii_sentiment_contrarian"`, phase 5, trial 26 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No strong
causal mechanism or institutionally-grounded named loser is asserted (§2). USD/JPY-Z's own wrong-signed result
is never assumed to transfer to EUR/USD (RESEARCH_RULES.md 0.12) — this is independent evidence either way.
