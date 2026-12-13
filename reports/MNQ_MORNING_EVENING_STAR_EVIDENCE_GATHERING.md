# MNQ Morning Star / Evening Star — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.346+)
**Status:** Track B, a ninth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **NULL, decisively.**

## 1. Motivation

Tests the classical 3-bar "Morning Star" / "Evening Star" candlestick reversal pattern (Nison-style Japanese candlestick literature) — genuinely distinct from every other candle-sequence construction already tested this program (Doji cluster/single-Doji, plain 2-bar engulfing, Three White Soldiers/Black Crows, Three Line Strike, conviction bar, two-sided rejection, body-gap run), none of which require the specific three-stage shape: a large directional bar, a small-body "indecision" bar, then a large opposite-directional bar closing back past the first bar's own midpoint.

**PATTERN-CONFIRMED account:** the sequence reflects a genuine capitulation (bar 1), a pause where control changes hands (bar 2), and a decisive reversal (bar 3) that continues in bar 3's own new direction. **PATTERN-FAILURE account:** one of the most widely-taught, decades-old candlestick patterns in existence (staleness gate); if priced in, bar 3's own apparent reversal is noise and price is more likely to resume the ORIGINAL (bar 1) direction. Both tested equally.

## 2. Construction

`scripts/mnq_morning_evening_star_evidence_gathering.py`. RTH-only, pure OHLC. "Large body" = at least 1.5× a causal, trailing 20-day average 1-minute body size (shifted one day, no lookahead). "Small body" (bar 2) = ≤30% of its own range. Confirmation requires bar 3's own close to cross back past bar 1's own midpoint. Fires at bar 3's own close — fully causal.

## 3. Result

| Block | PATTERN-CONFIRMED | PATTERN-FAILURE |
|---|---|---|
| Dev (n=2,988) | ns at all 3, essentially zero (mixed sign) | mirror image |
| Validation (n=2,976) | ns at all 3, leans failure (10m/15m near-zero, p=0.14-0.15) | mirror image |

No cell approaches significance in either block. Development shows essentially no effect at all (mixed sign, |mean|<0.00004); validation leans consistently toward pattern-failure at every horizon but never clears significance.

## 4. Classification

**NULL, decisively** — a genuinely well-powered sample (n≈2,976-2,988/block) showing no detectable directional tendency in either direction. Consistent with the staleness gate for one of the most famous candlestick patterns in existence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
