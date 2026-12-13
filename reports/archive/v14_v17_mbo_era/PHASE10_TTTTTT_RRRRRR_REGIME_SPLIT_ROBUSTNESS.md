# MNQ Phase 10 — Robustness Check on the GEX-Regime Trade Split (TTTTTT × RRRRRR)

**Not a new hypothesis, no variant-budget cost** (RESEARCH_RULES.md 0.14 — a robustness diagnostic on the already-
disclosed exploratory Phase 9 combination, `reports/PHASE9_MNQ_TTTTTT_RRRRRR_COMBINED_STRATEGY_ASSEMBLY.md`,
whose own limitations section explicitly named "the split's own sample was not CPCV-checked in this pass" as
an open gap). Directly closes that gap.

## Method

Leave-one-trade-out means, chronological-quartile means, and a first-half/second-half win-rate split, applied
separately to the negative/amplifying-GEX-regime subset (n=36) and the positive/dampening-GEX-regime subset
(n=32) of TTTTTT's own already-disclosed 68-trade sequential backtest.

## Result

**Negative/amplifying regime (n=36) — robustly, uniformly positive**: every one of the 36 leave-one-out means
stays positive (range +179.11 to +243.31, vs. a full-sample mean of +203.52); all 4 chronological quartiles are
positive (+364.9, +30.9, +72.6, +345.7); the win rate is identical (72%) in both the first and second half of
the sample. **No sign of outlier-dependence or a single-era artifact.**

**Positive/dampening regime (n=32) — positive but genuinely lumpier**: leave-one-out means also never turn
negative (range +72.52 to +162.27), but one of the four chronological quartiles is net negative (−153.9,
against +130.5/+162.3/+325.5 for the other three) — a real, disclosed weak patch, not glossed over. Win rate
improves from 62% (first half) to 75% (second half).

## Interpretation

The negative/amplifying-GEX-regime subset — the one RRRRRR's own dealer-hedging mechanism predicts should show
the stronger, more mechanically reinforced signal — is also the more internally robust of the two: no single
trade or quarter drives its own outperformance. The positive/dampening subset remains net positive and never
goes negative under leave-one-out, but is less uniformly consistent (one weak quartile). This strengthens,
without independently validating, the case for the GEX-regime-conditioned entry filter named as a future
candidate in the Phase 9 report — the negative-regime subset specifically looks like the more defensible half
of that split, not merely the larger-mean half.

## What does not change

Neither TTTTTT's, RRRRRR's, nor the Phase 9 combined design's own already-disclosed (exploratory, not
independently validated) status changes — this is a robustness characterization, not a new validation. Not
logged against the variant budget. **MNQ variant budget unchanged: 175 of 175 used, 0 remaining.**
