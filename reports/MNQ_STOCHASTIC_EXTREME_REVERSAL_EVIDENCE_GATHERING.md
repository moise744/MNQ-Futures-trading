# MNQ Stochastic Oscillator Extreme Reversal — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.299)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — decisively, negligible magnitude throughout.**

## 1. Motivation

A genuinely fresh, classical oscillator never before tested in this program: the Stochastic Oscillator (Lane, 1950s) — alongside RSI (v22.298, NULL) and MACD (v22.299, NULL), one of the most widely-taught technical indicators in existence, yet structurally distinct from both: RSI uses the ratio of average gains to average losses; the Stochastic Oscillator instead measures where the current close sits within the trailing high-low RANGE.

**Mechanism, both tested equally**: REVERSAL (the textbook prediction — %K crossing into overbought/oversold territory is overextended relative to its own recent range) vs. CONTINUATION (a genuine range-position extreme reflects real, still-unfolding directional pressure).

## 2. Construction

`scripts/mnq_stochastic_extreme_reversal_evidence_gathering.py`. RTH-only, pure OHLC. %K(14) = (close − lowest_low(14))/(highest_high(14) − lowest_low(14)) × 100, causal, per-day. Event = the first bar where %K crosses into overbought (≥80) or oversold (≤20) territory. Forward return signed onto the reversal prediction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 39,892 | −0.000006 | 0.4560 (ns, continuation) |
| Development | 10m | 39,891 | +0.000004 | 0.7193 (ns, reversal) |
| Development | 15m | 39,891 | +0.000009 | 0.5153 (ns, reversal) |
| Validation | 5m | 40,801 | +0.000001 | 0.8180 (ns, reversal) |
| Validation | 10m | 40,801 | +0.000005 | 0.6287 (ns, reversal) |
| Validation | 15m | 40,800 | −0.000005 | 0.7013 (ns, continuation) |

No cell approaches significance anywhere on a very large, well-powered sample (n≈39,900-40,800/block); every point estimate is negligible.

## 4. Classification

**NULL** — a decisively negative result, consistent with the staleness gate. Closes out the three most widely-taught technical indicators (RSI, MACD, Stochastic) as directional predictors on MNQ, all NULL.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
