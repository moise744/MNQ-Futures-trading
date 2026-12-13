# Phase 8 Follow-up — Hypothesis S: Early Exit at Value-Area Recovery vs. Fixed 5-Day Hold

**Not a new hypothesis test.** Directly motivated by
`PHASE8_HYPOTHESIS_S_DELAYED_CONFIRMATION_ENTRY.md`'s own finding that H_S's edge is front-loaded into the
first post-signal session. Natural follow-on question: if the mechanism's own thesis — price reverts back
toward the zone of genuine two-sided agreement it broke below — is confirmed early (price closes back at or
above the prior day's Value Area Low, the exact level the signal itself is defined against), does exiting
immediately rather than continuing to hold the fixed 5-day horizon improve results? Diagnostic Stage 2
exit-structure engineering on the already-validated mechanism, not logged against the variant budget.

## Design

Exit at the first close ≥ `prior_val` (the identical level used to define the original breakdown signal), or at
the fixed 5-trading-day mark, whichever comes first — compared against the already-validated fixed 5-day hold.

## Result

| Construction | n | Mean (pts) | Std | SR/bet | p |
|---|---|---|---|---|---|
| (a) Baseline: fixed 5-day hold | 171 | +84.96 | 378.78 | 0.2243 | 0.0044 |
| (b) Early exit at VAL recovery (or day 5) | 171 | +53.14 | 303.77 | 0.1749 | 0.0272 |
| Paired difference (b − a, same 171 signals) | — | **−31.82** | — | — | **0.0376** |

**Recovered to the target level before day 5 in 97 of 171 signals (56.7%)**, with a mean holding period of 3.20
days under the early-exit rule vs. the fixed 5 days. **The early exit is significantly worse, not better** —
both in raw mean (a paired, statistically significant −31.82pt shortfall) and in risk-adjusted terms
(SR/bet 0.1749 vs. 0.2243), despite genuinely lower variance (303.77 vs. 378.78) and a shorter average holding
period.

## Interpretation

The mechanism's own reversion move typically **overshoots** the reference level rather than stalling once it's
reached — "price reverts back toward value" turns out, empirically, to often continue past the exact boundary
that originally defined the signal, not stop there. Cutting the trade at the first sign the thesis is
"confirmed" leaves real money on the table, consistent with (and a useful complement to) the delayed-entry
finding: H_S's edge is front-loaded in *timing* (the first post-signal session matters most for whether the
trade works at all) but not front-loaded in *magnitude* relative to the reference level itself (the move
continues past it). Both findings point toward the same practical conclusion: this mechanism's entry and exit
timing are closer to already-optimal than a first-principles-plausible refinement would suggest — the
already-validated immediate-entry, fixed-5-day-hold construction is not an obviously improvable default.

## Disposition

Diagnostic, not logged against the variant budget. Does not change H_S's own Category C classification or its
existing entry/exit rule (fixed 5-day hold from immediate entry remains the validated construction). Two
natural execution-structure refinements (delayed confirmation entry, early value-recovery exit) have now both
been tested and both make results worse for mechanistically-understood reasons — this is useful negative
evidence that the original, simplest construction is closer to appropriate than either "obvious" refinement,
not a reason to keep searching for a third variant on the same theme without a new mechanism-level reason.
