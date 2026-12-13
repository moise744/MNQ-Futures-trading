# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis Z Pre-Registration: AAII Weekly Retail Sentiment (Contrarian Risk-Unwind Channel)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 26 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new data type: a weekly SURVEY of self-reported retail-investor sentiment, distinct from every already-tested risk/sentiment predictor on this track

Hypothesis C tested VIX (market-implied, options-priced volatility). Hypotheses G/H/V tested CFTC leveraged-
fund futures positioning (institutional, professionally-managed money). This hypothesis tests the AAII
(American Association of Individual Investors) weekly Bull-Bear Spread survey — a direct, self-reported
measure of US *retail* equity-investor sentiment, structurally distinct from both prior sources: not priced by
options markets, not a futures-positioning record of professional money, but a weekly poll of individual
investors' own stated bullish/bearish/neutral views on the stock market over the next six months. This is a
genuinely new data type for this track, already owned (reused from the MNQ track's own Hypothesis MMM,
`data/aaii_sentiment/sentiment_raw.xls`, 1987-2026, freely available, no new download — RESEARCH_RULES.md 0.11 data
reuse, never a result-transfer per 0.12).

**Mechanism reasoning**: the classical contrarian-sentiment argument (already applied to COT positioning on
this track) — a survey extreme in retail bullishness/bearishness is read as a crowded, sentiment-driven
positioning extreme prone to reversal, rather than genuine forward-looking information. Extended here to a
cross-asset risk-unwind channel: excess US retail equity bullishness is treated as a marker of a broadly
"risk-on," complacent market environment; an unwind of that complacency (equities pulling back, volatility
rising) is expected to be accompanied by a JPY safe-haven bid (yen strengthening, USD/JPY falling) — the same
general risk-sentiment-to-JPY transmission channel already tested via VIX (Hypothesis C, decisively confirmed
in the WRONG direction on USD/JPY — see disclosed caveat below) and equity co-movement (Hypotheses N/U), but
via a genuinely different, survey-based leading indicator rather than a market-priced one.

**Explicit disclosed tension, stated in advance**: Hypothesis C found USD/JPY's own VIX relationship
decisively wrong-signed (VIX up associated with USD/JPY UP, i.e., dollar strengthening, not the classic "yen
safe haven" direction) — this project's own speculative, unproven explanation there was that the US dollar
itself may be a dominant "flight to safety" currency, competing with or dominating JPY's own safe-haven role.
If that speculative reading is correct, this hypothesis's own predicted sign (JPY strengthens on a risk-
sentiment unwind) may also fail for the same underlying reason. This hypothesis is tested anyway, per RESEARCH_RULES.md
0.7's discipline against silently assuming a prior finding's own speculative explanation extends to a
genuinely new predictor without direct evidence — an honest, disclosed risk that this hypothesis may replicate
Hypothesis C's own wrong-signed finding for a related reason, not glossed over.

## 2. Named participant and sign

**Named participant**: individual/retail equity investors surveyed by AAII, whose own self-reported sentiment
extremes are proposed to be a crowded, information-poor positioning signal — a weaker, less institutionally-
grounded "named loser" than a futures-positioning or order-flow candidate, disclosed explicitly (consistent
with how this track has already treated every sentiment-extreme candidate).

**Sign, stated in advance**: **negative** — a higher (more bullish) AAII Bull-Bear Spread is predicted to
correlate with a LOWER subsequent USD/JPY return (JPY strengthens, USD/JPY falls) over the following week, via
the risk-unwind channel described above.

## 3. Construction — frozen

Reuses the already-verified AAII-parsing logic from the MNQ track's own Hypothesis MMM (`scripts/
phase5_hypothesis_mmm_aaii_sentiment.py`'s own `load_aaii()` function, RESEARCH_RULES.md 0.11 code reuse) — the
"SENTIMENT" sheet, `bull_bear_spread` column, weekly reported dates.

For each AAII report date `t` (weekly): find the USD/JPY daily close on or immediately before date `t`
(`close_entry`) and the daily close 5 trading days later (`close_exit`, approximating one calendar week
forward). Compute `fwd_ret = ln(close_exit) − ln(close_entry)`. Predictor: `bull_bear_spread[t]` (the raw
reported spread value, no z-scoring or transformation — matching Hypothesis C's own raw-VIX-level construction
rather than the COT family's own z-scored construction, since AAII's own spread is already a naturally bounded,
directly interpretable ratio-like quantity).

**Statistical tool**: Pearson correlation between `bull_bear_spread[t]` and `fwd_ret[t]`, identical statistical-
test shape to Hypothesis C's own VIX-vs-forward-return construction — reused deliberately (RESEARCH_RULES.md 0.11).

## 4. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation (`bull_bear_spread[t]`, `fwd_ret[t]`), α=0.05, one-tailed negative.
Gate 2 (validation block): identical construction, run and reported regardless of Gate 1's outcome for
transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_Z_aaii_sentiment_contrarian"`, phase 5, trial 26 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No strong
causal mechanism or institutionally-grounded named loser is asserted (§2, disclosed weaker standard). RESEARCH_RULES.md
0.7's discipline against silently inheriting Hypothesis C's own speculative "USD as dominant safe haven"
explanation applies explicitly (§1) — this test is independent evidence either way, not assumed to fail or
succeed based on that prior, unproven speculation.
