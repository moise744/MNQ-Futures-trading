# Phase 5 — Hypothesis AAA Results: Non-Monday Post-Closure RTH Effect — Inconclusive, Severely Underpowered

**Result: NOT SUPPORTED / genuinely uninterpretable, far thinner than anticipated.** Script:
`scripts/phase5_hypothesis_aaa_postclosure_nonmonday.py`.

## 1. What happened

The pre-registration anticipated "perhaps 15–25 occurrences over 5 years" for non-Monday, 2+ calendar-day
market closures. The actual count: **n=3** — all four-day-gap events, no two-day midweek-holiday cases at all.
This is because the corrected trading-date construction (reused throughout this session) already merges most
holiday-adjacent closures forward into the following Monday's own label (the Sunday-evening-sliver and
3-confirmed-holiday-evening merges), so genuinely non-Monday multi-day gaps turn out to be far rarer in this
specific 5-year sample than the pre-registration's own estimate assumed.

## 2. Result (reported for completeness, not as evidence either way)

n=3, mean=−78.58pt, p=0.2892, CI=[−177.00, +74.50] — an enormous confidence interval on 3 observations. This
cannot distinguish any hypothesis from any other; it is not evidence against a general post-closure-reopening
mechanism, and it is not evidence for one either.

## 3. Disposition

**Closed as inconclusive due to severe underpowering — the original mechanistic question (is the Monday effect
weekend-specific or a general closure-reopening phenomenon) remains genuinely open**, not resolved by this
attempt. A future test of this same question would need either a longer sample period or a broader definition
of "closure" (e.g., including single-day holiday closures, gap ≥ 1, which would capture more events but blur
the distinction from an ordinary overnight gap) — not pursued further this session given the budget is better
spent on a candidate that can actually produce an interpretable result.

## 4. Variant budget

Trial logged: `hypothesis_id="H_AAA_postclosure_nonmonday_rth"`, trial_id 81, phase 6. Genuine MNQ trial count
now **78 of 85, 7 remaining.**
