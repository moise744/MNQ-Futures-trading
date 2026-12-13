# MNQ MACD Crossover — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.298)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — decisively, negligible magnitude throughout.**

## 1. Motivation

A genuinely fresh, classical indicator never before tested in this program: MACD (Moving Average Convergence Divergence, Appel 1979) — alongside RSI (v22.298, NULL) one of the two most widely-taught technical indicators in existence. Distinct from RSI (a bounded oscillator) and the SMA rejection screen (a single trailing average as a level, not a convergence/divergence signal between two averages).

**Mechanism, both tested equally**: CONTINUATION/TREND-CONFIRMATION (the textbook "buy/sell signal" reading — a MACD-signal-line crossover reflects accelerating momentum that persists) vs. REVERSAL/EXHAUSTION (the crossover instead marks an already-priced-in, late-stage move).

## 2. Construction

`scripts/mnq_macd_crossover_evidence_gathering.py`. RTH-only, pure OHLC. MACD = EMA(12) − EMA(26); signal = EMA(9) of MACD; both causal, per-day. Event = the first bar where MACD crosses its own signal line. Forward return signed onto the crossover's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 21,789 | −0.000004 | 0.5833 (ns, reversal) |
| Development | 10m | 21,789 | −0.000007 | 0.5100 (ns, reversal) |
| Development | 15m | 21,789 | −0.000009 | 0.4287 (ns, reversal) |
| Validation | 5m | 21,807 | −0.000005 | 0.5593 (ns, reversal) |
| Validation | 10m | 21,807 | +0.000001 | 0.9060 (ns, continuation) |
| Validation | 15m | 21,806 | +0.000001 | 0.8440 (ns, continuation) |

No cell approaches significance anywhere on a very large, well-powered sample (n≈21,800/block); every point estimate is negligible (≤0.00001), not merely non-significant.

## 4. Classification

**NULL** — a decisively negative result, consistent with the staleness gate for the two most famous indicators in existence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
