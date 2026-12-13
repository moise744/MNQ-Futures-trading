# XAU/USD Three Soldiers/Crows: Realistic-Cost Check — REJECTED as Tradable

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.122)
**Status:** Follow-up on the v22.121 MARGINAL candidate (6/6-year sign consistency, high firing frequency, flagged as worth a cost check specifically because of its own frequency). `scripts/xauusd_three_soldiers_crows_cost_check.py`.

## 1. Construction

Net-of-real-spread return at the 10-minute horizon (closest to pooled significance), fading the pattern's own direction (this candidate's edge is reversal-leaning), using the corpus's own real bar-level bid/ask spread — not an assumed cost.

## 2. Result — decisive, not a power problem

| Block | n | net mean (price units) | p | Win rate |
|---|---|---|---|---|
| Dev | 17,949 | −0.2811 | **0.0000** | 39.0% |
| Validation | 18,330 | −0.3526 | **0.0000** | 39.8% |
| Pooled | 36,279 | −0.3172 | **0.0000** | 39.4% |

**Both blocks are SIGNIFICANTLY NEGATIVE net of real cost** — this is a clean, decisive rejection, not the "real point estimate, individually-underpowered block" shape seen with `XAUUSD_ARLB1`'s own cost check. The gross statistical edge (1-2 basis points) is simply too small to clear the real bid/ask spread — the same pattern already documented for MNQ's own hourly-mark reversal (v22.57-60) and the cross-instrument streak-monotonic-body-reversal (v22.78): a genuine, well-replicated statistical existence that real transaction costs decisively overwhelm.

## 3. Conclusion

**REJECTED as tradable (Question C, Part I §6).** Despite its unusually strong 6/6-year sign consistency and high firing frequency — exactly the shape this program's current search was hoping might produce a smoother monthly P&L — the effect is too small relative to real spread costs to survive at all, let alone profitably. This closes out the Three White Soldiers/Black Crows family on XAU/USD as a tradable candidate. The underlying statistical-existence finding (MARGINAL, v22.121) stands unchanged as a valid, if untradable, research result.

**A useful, generalizable lesson for the current monthly-consistency-motivated search**: high frequency alone is not sufficient — a small, frequent edge must ALSO clear the real cost floor before its own frequency can translate into a smooth monthly P&L. The search should prioritize candidates with a per-trade edge comfortably above the instrument's own real transaction cost, not merely candidates that fire often.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
