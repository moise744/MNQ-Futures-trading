# MNQ Daily Staircase (3-Day Higher-Highs/Higher-Lows) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.362+)
**Status:** Track B, a twentieth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Tests a daily-resolution "staircase" market-structure pattern — three consecutive RTH trading days each setting a strictly higher high AND a strictly higher low than the prior day (a classic discretionary uptrend structure), or the mirror. Genuinely distinct from the already-tested intraday fractal swing-point structure (v19.6, MARGINAL, a bar-level K=3 confirmation, not a daily-bar sequence), the daily close-based streak (v22.137, NULL, tests only the close's own direction), and the 2-day combined level (v22.355, NULL, a static range, not a directional staircase).

**CONTINUATION account:** three consecutive days of genuine structure reflects a real, still-developing trend. **REVERSAL/EXHAUSTION account** (staleness gate): a widely-taught "overextended" discretionary belief; the structure represents a crowded, well-recognized trend ripe for a pullback. Both tested equally.

## 2. Construction

`scripts/mnq_daily_staircase_structure_evidence_gathering.py`. Daily resolution. Staircase-up = day t's own high/low both strictly higher than day (t-1)'s own, which are both strictly higher than day (t-2)'s own; staircase-down is the mirror. Forward return = the following trading day's own full RTH-session return.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=309) | ns, reversal-leaning (p=0.2513) | mirror image |
| Validation (n=284) | ns, continuation-leaning (p=0.4780) | mirror image |

No cell approaches significance in either block; the sign flips entirely between blocks.

## 4. Classification

**NULL.**

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
