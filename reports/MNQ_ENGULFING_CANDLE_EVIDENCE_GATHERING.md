# MNQ — Classical Engulfing Candle Pattern

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.85)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_engulfing_candle_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, classical candlestick construction never tested in this program: the "Engulfing Candle" reversal pattern — a BODY-based 2-candle pattern (the second candle's own open/close body fully contains the first candle's own body, with the two candles opposite in direction). Distinct from the already-tested "outside bar" (v22.27, NULL), which is a RANGE-based construction (second bar's own high/low fully contains the first's), not a body-based one — classical candlestick theory treats these as different signals.

## 2. Mechanism (named loser, Part II §II.6)

The classical reversal account: a bearish-to-bullish (or bullish-to-bearish) engulfing body reflects a decisive reversal of net order-flow pressure within a single bar, with participants still positioned in the prior bar's own direction the losing side. Per the staleness gate (Part II §II.7): one of the most widely-taught candlestick patterns in retail technical analysis — a strong prior expectation of a null applies, disclosed here before any result was seen.

## 3. Construction

RTH-only, pure OHLC. Bullish engulfing = prior bar bearish, current bar bullish, current bar's own body fully contains the prior bar's own body. Bearish engulfing = the mirror. Forward return signed onto the engulfing bar's own implied direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 5m | 43,412 | −0.000006 | 0.3227 |
| Dev | 10m | 43,411 | −0.000014 | 0.1553 |
| Dev | 15m | 43,411 | −0.000015 | 0.1887 |
| Val | 5m | 44,660 | −0.000002 | 0.7340 |
| Val | 10m | 44,659 | −0.000004 | 0.6880 |
| Val | 15m | 44,659 | −0.000000 | 0.9847 |

## 5. Interpretation

**A decisively clean null.** On a very large, well-powered sample (n≈43,000-44,000 per block, among the largest in this program), no cell approaches significance and every point estimate is essentially zero (0.000000–0.000015) — this is a genuinely decisive absence of effect, not an underpowered one. Consistent with the staleness gate for one of the most widely-taught candlestick patterns in retail technical analysis.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
