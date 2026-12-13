# Phase 6 Follow-up — Hypothesis S: No Significant OpEx-Conditioning Effect

**Not a new hypothesis test.** Direct follow-up to the volatility-compression finding originally reported in
`MONTHLY_OPEX_EVIDENCE_GATHERING.md` §2: does H_S's own edge behave differently near monthly options
expiration?

**Correction note (added after this report was written): that motivating finding was subsequently shown
(`MONTHLY_OPEX_EVIDENCE_GATHERING.md` §5) to be a generic day-of-week volatility confound, not a genuine
options-expiration effect — every weekday shows the same kind of significant pre/post range shift, and OpEx
Fridays are statistically indistinguishable from ordinary Fridays (p=0.804).** This report's own result below
is unaffected by that correction — it tests H_S directly against calendar OpEx timing, not against the
mechanism explanation — so its conclusion (no significant OpEx-conditioning effect on H_S) stands. Read as
"H_S's edge does not depend on proximity to monthly options-expiration dates," not as confirmation of any
options-specific mechanism.

## Result

| | n | Mean | p |
|---|---|---|---|
| Near-OpEx (within 5 trading days) | 74 | +103.68 pts | 0.029 |
| Away-from-OpEx | 97 | +70.68 pts | 0.060 |
| **Difference (near − away)** | — | **+33.00 pts** | **0.564** |

Near-OpEx bets individually clear significance and away-from-OpEx bets narrowly miss it — but **the direct
difference between the two groups is not significant** (wide CI, [−81.51, +144.90], comfortably includes
zero). This is the expected pattern from splitting an already-modest-effect-size sample into two smaller
groups (74 and 97), not evidence of a genuine regime dependency.

## Interpretation

**No significant OpEx-conditioning effect found — a reassuring robustness result for H_S, not a new lead.**
The edge does not appear to concentrate in or depend on monthly-expiration timing; it holds similarly in both
subgroups. This closes the specific follow-up question raised by the OpEx volatility finding without
complicating H_S's own profile.

## Disposition

Diagnostic, not logged against the variant budget. H_S's known open questions (2022 weakness cause, still
unresolved) are unaffected by this check.
