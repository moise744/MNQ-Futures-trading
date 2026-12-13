# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis Z Pre-Registration: AAII Weekly Retail Sentiment (Contrarian Risk-Unwind Channel)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 26 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the AAII-sentiment replication

USD/JPY Hypothesis Z found a decisively significant WRONG-signed result (r=+0.0807, p=0.0294). EUR/USD
Hypothesis Z found a genuine, correctly-signed development-block near-pass (r=−0.0733, p=0.0478, actually
clearing Gate 1) that its own validation block did not corroborate. This hypothesis completes the 3-pair
replication on GBP/USD, directly motivated by the same question already raised for EUR/USD: does GBP/USD share
USD/JPY's own decisive rejection, or does it instead pattern with EUR/USD's own more encouraging (if still
NOT SUPPORTED) result — consistent with this session's own broader finding (Hypothesis Y's OLS decomposition)
that GBP/USD, like EUR/USD, does not share USD/JPY's own cross-block instability.

Sourced from the same seed and data source as USD/JPY-Z and EUR/USD-Z (`data/aaii_sentiment/sentiment_raw.xls`,
reused parsing logic, RESEARCH_RULES.md 0.11). Per RESEARCH_RULES.md 0.12/0.15, rank-6 only, tested fresh on this project's own
independently-verified GBP/USD data.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical to USD/JPY-Z and EUR/USD-Z — excess US retail equity bullishness read as a crowded
"risk-on" positioning extreme; an unwind is expected to be accompanied by a broad flight-to-quality flow. For
GBP/USD, the classic "GBP is a risk currency" framing predicts a NEGATIVE sign (matching EUR/USD-Z's own
convention, both pairs sharing the USD-per-foreign-currency quoting convention, the mirror of USD/JPY's own
JPY-per-USD convention).

**Named participant**: unchanged — a weaker, less institutionally-grounded "named loser" than a futures-
positioning or order-flow candidate, disclosed explicitly, matching the prior two legs' own standard.

**Sign, stated in advance**: **negative**, matching EUR/USD-Z's own convention.

## 3. Construction — frozen, identical to the prior two legs

Reuses the already-verified `load_aaii()` parsing logic (RESEARCH_RULES.md 0.11). For each AAII report date `t`:
GBP/USD daily close on or immediately before date `t` (`close_entry`), and the close 5 trading days later
(`close_exit`). `fwd_ret = ln(close_exit) − ln(close_entry)`. Predictor: `bull_bear_spread[t]` (raw value, no
transformation).

**Statistical tool**: Pearson correlation between `bull_bear_spread[t]` and `fwd_ret[t]` — identical to both
prior legs' own construction, reused deliberately (RESEARCH_RULES.md 0.11).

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

`hypothesis_id="FXGOLD_GBPUSD_Z_aaii_sentiment_contrarian"`, phase 5, trial 26 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No strong
causal mechanism or institutionally-grounded named loser is asserted (§2). Neither USD/JPY-Z's nor EUR/USD-Z's
own results are assumed to transfer to GBP/USD (RESEARCH_RULES.md 0.12) — this is independent evidence either way.
