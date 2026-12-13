# MNQ CBOE SKEW Level → Forward Volatility — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.205)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A fresh magnitude (Question A) question using the already-owned CBOE SKEW index data: does the SKEW index's own *level* (not its day-over-day change, already tested in v22.107, NULL) predict forward realized volatility in MNQ? SKEW measures the relative price of deep out-of-the-money S&P 500 puts vs. at-the-money options — a "tail-risk pricing" gauge.

**Mechanism (Question A only), both disclosed up front**: INFORMATION account (elevated SKEW reflects genuine tail-risk hedging demand, predicting larger forward volatility) vs. NULL/NOISE account (SKEW is well-documented to spike during calm, not crash-prone, markets — a widely-discussed reason to expect no reliable signal, or even the opposite sign).

## 2. Construction

`scripts/mnq_skew_level_volatility_evidence_gathering.py`. SKEW's own level (1-day-lagged, causal), terciled; target = MNQ's own forward 5-day realized volatility.

## 3. Result — the primary hypothesis is contradicted; the disclosed alternative is confirmed

| Block | n | Low-SKEW mean fwd vol | High-SKEW mean fwd vol | diff | p |
|---|---|---|---|---|---|
| Development (2020-2022) | 774 | 0.016144 | 0.009139 | −0.007005 | **0.0000** |
| Validation (2023-2025) | 768 | 0.010535 | 0.009416 | −0.001119 | 0.209 |

Development is decisively significant — but high SKEW predicts *smaller*, not larger, forward volatility, the opposite of the primary "information" hypothesis. This confirms, rather than contradicts, the disclosed alternative account: elevated SKEW empirically coincides with calm, low-realized-volatility markets (plausibly because a low realized-vol regime pushes relative OTM put pricing higher as a hedging-cost floor). Validation stays correctly signed (same direction) but fades to non-significance.

## 4. Classification

**MARGINAL.** A real, decisively significant development-block effect that fades (but does not flip) in validation — this program's own recurring shape. The primary information hypothesis is not supported; the result instead corroborates the disclosed "SKEW rises during calm markets" account, itself a well-known market characteristic rather than a new discovery.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
