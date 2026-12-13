# XAU/USD — NR7 ("Narrowest Range of 7") Breakout

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.84)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_nr7_breakout_evidence_gathering.py`

## 1. Motivation

The same classical NR7 setup just tested on MNQ (v22.83, NULL), never tested on XAU/USD. Built and parameterized entirely fresh for this instrument, per Part I §2/§22's own cross-asset-independence requirement — no assumption the MNQ null transfers.

## 2. Construction

NY-session-only, pure OHLC, daily bars. NR7 day = NY-session range is the minimum of the trailing 7 trading days. The following day's own first bar closing beyond the NR7 day's own high/low defines a breakout event. Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 5m | 223 | −0.000113 | **0.0253** |
| Dev | 10m | 223 | −0.000150 | 0.1687 |
| Dev | 15m | 223 | −0.000144 | 0.3587 |
| Dev | 30m | 223 | −0.000274 | 0.3207 |
| Dev | 60m | 223 | −0.000114 | 0.7680 |
| Val | 5m | 227 | +0.000009 | 0.9133 |
| Val | 10m | 227 | −0.000025 | 0.3947 |
| Val | 15m | 227 | +0.000049 | 0.9833 |
| Val | 30m | 227 | −0.000058 | 0.3180 |
| Val | 60m | 227 | +0.000063 | 0.6707 |

## 4. Interpretation

**A clean null.** Development shows one weakly significant cell (5m, fade-leaning), but this is the only significant result out of 10 cells tested — consistent with what pure chance alone would produce at α=0.05 — and it does not replicate in validation, where the 5m cell is essentially flat and inconsistently signed across horizons with development. Mirrors MNQ's own already-NULL result for the same setup (v22.83) — two independently-earned nulls for the same classical named pattern on two different instruments.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
