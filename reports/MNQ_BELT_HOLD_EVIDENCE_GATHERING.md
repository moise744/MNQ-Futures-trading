# MNQ Belt Hold — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.349+)
**Status:** Track B, a twelfth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **NULL, decisively.**

## 1. Motivation

Tests the classical single-bar "Belt Hold" candlestick pattern — a bar that OPENS at (or very near) its own extreme (the low for a bullish belt hold, the high for a bearish one), with no opposite wick, and closes strongly in the opposite direction with a large body. Genuinely distinct from every other single-bar construction already tested this program: the rejection candle (v19.3, NULL, requires a large WICK, the opposite geometry), the conviction bar (v22.259, MARGINAL, large range + close near an extreme, but does NOT require the OPEN to be at the opposite extreme), and the two-sided rejection bar (v22.279, NULL, requires wicks on BOTH ends).

**CONTINUATION account** (classical reading): one-sided conviction from the very first tick suggests genuine, still-unfolding pressure likely to continue. **REVERSAL account** (staleness gate): a single bar this extreme is a violent, unsustainable move likely to revert. Both tested equally.

## 2. Construction

`scripts/mnq_belt_hold_evidence_gathering.py`. RTH-only, pure OHLC. "Opens at its own extreme" = open within 10% of the bar's own range from the low (bullish) or high (bearish). "Large body" = at least 1.5× the same causal trailing-20-day average body-size threshold used for the Morning/Evening Star and Harami screens. Fires at the bar's own close — fully causal, single-bar.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=32,615) | ns at all 3, negligible magnitude (\|mean\|≤0.000018) | mirror image |
| Validation (n=33,322) | ns at all 3, negligible magnitude (\|mean\|≤0.000008) | mirror image |

No cell approaches significance in either block on a very large, well-powered sample.

## 4. Classification

**NULL, decisively.**

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
