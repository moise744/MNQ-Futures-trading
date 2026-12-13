# MNQ ADX Trend-Strength Crossover — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.300)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A genuinely fresh, classical Wilder (1978) indicator never before tested in this program: ADX (Average Directional Index) — the companion indicator to RSI (also Wilder's own), but measuring TREND STRENGTH specifically, not a bounded oscillator. Genuinely distinct from RSI/MACD/Stochastic (v22.298-300, all NULL), which test whether an extreme oscillator reading predicts reversal or continuation; ADX instead asks whether a rising trend-strength regime predicts persistence of the current directional bias.

**Mechanism, both tested equally**: CONTINUATION (the textbook prediction — ADX crossing above 25 while +DI/-DI already shows a clear directional lean reflects a genuine, strengthening trend) vs. REVERSAL/EXHAUSTION (a newly-crossed high-ADX reading marks a climactic, late-stage extreme that reverses).

## 2. Construction

`scripts/mnq_adx_trend_strength_evidence_gathering.py`. RTH-only, pure OHLC. Standard Wilder Directional Movement System (+DM/-DM, True Range, Wilder-smoothed +DI/-DI/ADX), causal, per-day. Event = the first bar where ADX crosses above 25; direction = sign(+DI − −DI). Forward return signed onto that direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 4,635 | −0.000028 | 0.2493 (ns, reversal) |
| Development | 10m | 4,635 | −0.000019 | 0.5500 (ns, reversal) |
| Development | 15m | 4,635 | −0.000023 | 0.6007 (ns, reversal) |
| Validation | 5m | 4,545 | −0.000007 | 0.8013 (ns, reversal) |
| Validation | 10m | 4,545 | −0.000006 | 0.9013 (ns, reversal) |
| Validation | 15m | 4,545 | +0.000015 | 0.6073 (ns, continuation) |

No cell approaches significance anywhere; 5 of 6 cells lean weakly reversal, a mild non-significant texture, not escalated.

## 4. Classification

**NULL** — no detectable directional content from an ADX trend-strength crossover.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
