# XAU/USD — ADR Consumption Exhaustion (Morning Move vs. Typical Daily Range)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.93)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_adr_consumption_exhaustion_evidence_gathering.py`

## 1. Motivation

The ADR-consumption morning-exhaustion construction just tested on MNQ (v22.92, NULL), applied to XAU/USD's own NY session. Built fresh — no assumption the MNQ null transfers (Part I §2/§22).

## 2. Construction

Identical in spirit to the MNQ version: ADR = trailing 20-day average NY-session range (causal); consumption at midday (12:00 ET, midway through the NY session) = range-so-far / ADR; top-decile-consumption days eligible; forward return from midday to NY-session close, signed onto the morning's own net direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | n eligible days | mean | p |
|---|---|---|---|
| Dev | 92 | +0.000149 | 0.6947 (continuation-leaning) |
| Val | 94 | +0.000077 | 0.8133 (continuation-leaning) |

## 4. Interpretation

**A clean null.** Neither block is significant, and both point estimates are negligible in magnitude. Unlike MNQ's own version of this test (which showed a sign flip between blocks), XAU/USD's two blocks agree on a weak continuation lean — but the magnitudes are too small to be meaningful, and neither approaches significance.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
