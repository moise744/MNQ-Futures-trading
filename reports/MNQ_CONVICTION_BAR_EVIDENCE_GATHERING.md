# MNQ Conviction Bar (Large Range + Close-Near-Extreme) — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.258)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified MARGINAL.**

## 1. Motivation

A genuinely novel combination never jointly tested in this program: a "conviction bar" — a bar with an unusually LARGE range (top-decile, causal) that ALSO closes very near its own extreme (within 15% of its own high or low). Prior screens tested bar SIZE (v19.1, extreme return z-score) and candle wick GEOMETRY (v19.3, rejection candle, NULL) each in isolation; this is the first screen to require both jointly — a large bar that closes near its own extreme shows no immediate rejection at all, the opposite structural signature from a rejection/pin-bar candle.

**Mechanism, named loser, both tested equally**: CONTINUATION (a large-range bar closing at its own extreme reflects one-sided pressure that met no resistance whatsoever within the bar itself — the path of least resistance continues) vs. REVERSAL (an unusually large, un-rejected move is itself evidence of an overextension/climax that reverses once the immediate order-flow burst is absorbed).

## 2. Construction

`scripts/mnq_conviction_bar_evidence_gathering.py`. RTH-only, pure OHLC. Bar range causally z-scored (as a ratio) against a trailing 20-day distribution; top-decile range AND close within 15% of the bar's own high (bullish) or low (bearish) jointly define the event; forward return signed onto the bar's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a real, well-powered development effect that fades to zero in validation

| Block | Horizon | n | REVERSAL mean | p |
|---|---|---|---|---|
| Development | 5m | 13,414 | +0.000024 | 0.2673 |
| Development | 10m | 13,414 | +0.000083 | **0.0127 (SIGNIFICANT)** |
| Development | 15m | 13,414 | +0.000094 | **0.0200 (SIGNIFICANT)** |
| Validation | 5m | 13,410 | −0.000003 | 0.8493 |
| Validation | 10m | 13,409 | +0.000004 | 0.8947 |
| Validation | 15m | 13,409 | +0.000012 | 0.7353 |

(CONTINUATION is the exact mirror of REVERSAL by construction.) Development is decisively reversal-leaning at 10m/15m on a very large, well-powered sample; validation fades to essentially exactly zero at every horizon — the classic "real dev effect, fades in validation" shape (matching this program's own very first screen, v19.1), not a suspicious asymmetry.

## 4. Classification

**MARGINAL.** A real, sign-consistent, well-powered development-block effect, insufficient for SUPPORTED/PROMISING once validation is honestly checked.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
