# MNQ RSI Extreme Reversal — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.297)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A genuinely fresh, classical oscillator-based construction never actually tested as its own dedicated screen anywhere in this program's revision history: the Relative Strength Index (Wilder, 1978) — one of the single most widely-taught mean-reversion oscillators in retail technical analysis (RSI is mentioned once in RESEARCH_RULES.md, purely as a hypothetical example of the "no significance chasing" discipline — never run as an actual candidate before this screen). Distinct from the plain SMA rejection screen (v22.277/278, NULL), which tested price relative to a trailing average, not a bounded momentum oscillator.

**Mechanism, both tested equally**: REVERSAL (the textbook prediction — an RSI crossing into overbought/oversold territory reflects an overextended, exhausted move that should mean-revert) vs. CONTINUATION (a genuine RSI extreme reflects real, still-unfolding momentum that should persist).

## 2. Construction

`scripts/mnq_rsi_extreme_reversal_evidence_gathering.py`. RTH-only, pure OHLC. Wilder's RSI(14), causal, per-day (no cross-day contamination). Event = the first bar where RSI crosses from the neutral zone into overbought (≥70) or oversold (≤30) territory. Forward return signed onto the reversal prediction, 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 7,555 | +0.000036 | 0.1067 (ns, reversal) |
| Development | 10m | 7,554 | +0.000037 | 0.2240 (ns, reversal) |
| Development | 15m | 7,553 | +0.000063 | 0.1620 (ns, reversal) |
| Validation | 5m | 7,032 | +0.000008 | 0.5973 (ns, reversal) |
| Validation | 10m | 7,032 | −0.000005 | 0.8880 (ns, continuation) |
| Validation | 15m | 7,032 | −0.000027 | 0.4760 (ns, continuation) |

No cell approaches significance anywhere; development leans weakly reversal throughout, validation drifts from reversal to continuation by 10-15m — a mild, non-significant inconsistency, not escalated.

## 4. Classification

**NULL** — consistent with the staleness gate for one of the most famous indicators in existence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
