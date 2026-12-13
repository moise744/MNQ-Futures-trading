# MNQ Three Line Strike — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.286)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A genuinely fresh, classical 4-bar candlestick pattern never before tested in this program: the "Three Line Strike" — three consecutive same-direction bars, immediately followed by a fourth bar in the OPPOSITE direction that closes beyond the OPEN of the FIRST of the three bars (fully engulfing the entire 3-bar move). Distinct from Three White Soldiers/Black Crows (v22.120/121, requires each of 3 bars to close strongly near its own extreme, no 4th engulfing bar) and the plain 2-bar engulfing/outside bar (v22.27/85). Staleness-gate expectation disclosed up front.

**Mechanism, both tested equally**: CONTINUATION (the pattern's own folklore prediction — the aggressive engulfing bar reflects trapped counter-trend traders being forced out, and the underlying 3-bar trend soon reasserts) vs. REVERSAL (the more conventional reading — an engulfing bar this large reflects a genuine change in control that persists).

## 2. Construction

`scripts/mnq_three_line_strike_evidence_gathering.py`. RTH-only, pure OHLC. Three consecutive same-direction bars, followed by a same-day 4th bar in the opposite direction that closes beyond the first bar's own open. Forward return signed onto the original 3-bar trend's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 2,613 | +0.000002 | 0.8847 (ns, continuation) |
| Development | 10m | 2,613 | +0.000021 | 0.6387 (ns, continuation) |
| Development | 15m | 2,613 | −0.000046 | 0.4480 (ns, reversal) |
| Validation | 5m | 2,723 | +0.000010 | 0.6320 (ns, continuation) |
| Validation | 10m | 2,723 | +0.000004 | 0.9307 (ns, continuation) |
| Validation | 15m | 2,723 | −0.000021 | 0.5053 (ns, reversal) |

No cell approaches significance anywhere; the sign is consistent within each horizon across both blocks (continuation-leaning at 5/10m, reversal-leaning at 15m — a mild, non-significant texture, not escalated).

## 4. Classification

**NULL** — consistent with the staleness gate for another widely-known classical candlestick pattern.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
