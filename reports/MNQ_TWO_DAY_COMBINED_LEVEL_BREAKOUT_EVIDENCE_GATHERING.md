# MNQ Two-Day Combined Level Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.354+)
**Status:** Track B, a fifteenth fresh BASE mechanism this segment (first structural/level construction per the v22.354 synthesis's own recommendation). Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Tests the prior TWO RTH days' own COMBINED high/low — a multi-day reference range genuinely distinct from the single prior-day level (v19.5, NULL), the overnight level (v21.6, MARGINAL), the fractal swing point (v19.6, MARGINAL), and the prior calendar week's own high/low (v22.353, NULL, a much longer 5-day window).

**CONTINUATION account:** a range surviving two full trading days represents a more thoroughly-tested consensus boundary, so a break carries more informational weight and is more likely to continue. **REVERSAL account:** exactly because the range has survived two days, it is more heavily-watched and more heavily-defended, so its initial break is more likely a stop-run the market fades. Both tested equally.

## 2. Construction

`scripts/mnq_two_day_combined_level_breakout_evidence_gathering.py`. RTH-only, pure OHLC. Combined level = max(high)/min(low) across the prior two RTH trading days, fully known before today's own session begins. Event = the first bar today whose own close breaks beyond that combined range, first per direction per day.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=587) | ns at all 3, reversal-leaning (best p=0.1920) | mirror image |
| Validation (n=578) | ns at all 3, continuation-leaning (best p=0.2593) | mirror image |

No cell approaches significance in either block; the sign flips entirely between blocks, not a fading real effect.

## 4. Classification

**NULL.**

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
