# MNQ: Monday-Range Weekly Breakout — a Larger-Magnitude, Weekly-Timeframe Construction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.127)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Motivated by the current search's own accumulated lesson: several recent candidates had real sign-consistency but failed once real costs were applied, because their own gross magnitude was too small — a multi-day holding period should mechanically produce larger, more cost-resistant point moves.

## 1. Construction

A genuinely fresh weekly-timeframe construction never tested in this program: Monday's own RTH range (high/low) as a reference level for the rest of the trading week. `scripts/mnq_monday_range_week_breakout_evidence_gathering.py`. Genuinely distinct from every prior weekly/daily construction (day-of-week tests Monday's own return, not a level; turn-of-month; Friday close-unwind tests the week's own cumulative trend, not a level break; the weekend-gap family tests the Friday-to-Monday gap, not an intra-week level).

**Construction**: event = the first bar Tuesday-Friday whose own close breaks Monday's own RTH range; target = the return from the break's own close through that week's own Friday RTH close, signed onto break direction.

**Mechanism, named loser**: CONTINUATION (the market resolving genuine uncertainty as real weekly participation builds) vs. REVERSAL (Monday's own thin, tentative range is an information-poor anchor later flow reverses), both tested equally.

## 2. Result

| Block | n | mean | p |
|---|---|---|---|
| Dev | 155 | −0.000096 | 0.9427 (not significant, reversal-leaning) |
| Validation | 152 | +0.002154 | 0.1787 (not significant, continuation-leaning) |

No significance in either block, and the sign flips entirely between blocks — a genuine inconsistency, not a fade of a real effect.

## 3. Classification

**NULL.** The weekly timeframe did not produce a detectable effect here, though the small sample size (n≈150/block, once-per-week events) limits statistical power relative to intraday constructions — a genuine, disclosed limitation of this timeframe choice, not necessarily proof of no effect. Not escalated or re-tested with a different construction this session.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
