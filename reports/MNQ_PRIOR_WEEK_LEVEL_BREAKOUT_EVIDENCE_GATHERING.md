# MNQ Prior-Week Level Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.352+)
**Status:** Track B, a fourteenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **NULL, with a disclosed power caveat.**

## 1. Motivation

Tests the first break of the PRIOR CALENDAR WEEK's own high/low — a genuinely fresh weekly-level construction, distinct from the already-tested Monday Range Week Breakout (v22.127, NULL, which uses Monday's own single-day range as the reference, not the full prior week's own high/low) and from every daily/overnight/swing-point level already tested (v19.5, v21.3, v21.6, v22.13, all much shorter-horizon reference windows).

**CONTINUATION account:** a genuine break of an entire week's own established range reflects a real regime/sentiment shift, likely to continue through the new week. **REVERSAL account:** the prior week's own high/low is a widely-watched level, and its initial break is a stop-run/liquidity-sweep the market fades once triggered orders are absorbed. Both tested equally.

## 2. Construction

`scripts/mnq_prior_week_level_breakout_evidence_gathering.py`. Daily resolution (RTH full-session bars). Prior-week high/low = max(high)/min(low) of all RTH trading days in the immediately preceding ISO calendar week — fully known before the current week begins. Event = the first trading day in the current week whose own RTH session closes beyond that level, first per direction per week. Forward return from the breakout day's own close at 1/3/5 trading days.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=133) | ns at all 3, sign inconsistent (1d reversal-leaning, 3d/5d continuation-leaning) | mirror image |
| Validation (n=125) | ns at all 3, sign inconsistent (1d/3d reversal-leaning, 5d continuation-leaning) | mirror image |

No cell approaches significance in either block; a genuine power limitation applies (once-per-week events, n≈125-133/block), but the sign instability itself argues against a real effect at this construction, not merely insufficient power.

## 4. Classification

**NULL, with a disclosed power caveat** — a genuine event-rarity limitation, but the inconsistent sign both within and between blocks reads as noise rather than a diluted real effect.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
