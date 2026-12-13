# XAU/USD — Classical Engulfing Candle Pattern

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.86)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_engulfing_candle_evidence_gathering.py`

## 1. Motivation

The same classical body-based "Engulfing Candle" pattern just tested on MNQ (v22.85, decisive NULL), never tested on XAU/USD. Built fresh for this instrument per Part I §2/§22's own cross-asset-independence requirement.

## 2. Construction

Identical to the MNQ version. NY-session-only. Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 5m | 62,519 | −0.000010 | **0.0020** |
| Dev | 10m | 62,517 | −0.000006 | 0.1593 |
| Dev | 15m | 62,516 | −0.000010 | 0.0760 |
| Val | 5m | 57,007 | −0.000001 | 0.8093 |
| Val | 10m | 57,006 | +0.000006 | 0.2127 |
| Val | 15m | 57,006 | −0.000003 | 0.6053 |

## 4. Interpretation

**A clean null.** Development shows one significant cell (5m), but the magnitude is negligible (−0.00001) and it does not hold at the longer 10m/15m horizons within the same block. Validation shows no significant cell anywhere, is essentially flat, and even flips sign at 10m. Mirrors MNQ's own decisive null for the same pattern (v22.85) — two independently-earned nulls on two different instruments.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
