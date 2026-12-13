# Phase 5 — Hypothesis YY Results: Monday-RTH Effect Conditioned on Prior-Week Trend — No Real Concentration, Power Difference Instead

**Result: mixed on the frozen per-group rule, but the honest read is "no meaningful regime split."** Executed
exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_YY_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_yy_monday_rth_weekly_trend.py`.

## 1. Result

| Group | n | mean | p | Decision (frozen rule) |
|---|---|---|---|---|
| Up week | 138 | +27.89 pt | 0.0056 | SUPPORTED |
| Down week | 118 | +20.11 pt | 0.1720 | NOT SUPPORTED |
| Pooled (reference, unconditional) | 256 | +24.31 pt | 0.0048 | — |

## 2. Interpretation — this is NOT a clean concentration finding, unlike H35's own precedent for XAU/USD H27

Applying the frozen per-group rule literally, only the up-week group clears significance. But **the two groups'
point estimates are not dramatically different** (+27.89 vs +20.11pt — both close to, and on the same side of,
the pooled +24.31pt reference) and both are directionally positive, consistent with the pooled effect. This is a
materially different pattern from H35's own genuine concentration finding for XAU/USD's H27 (where the
above-median group's mean was roughly double the below-median group's, and the below-median group was close to
zero). Here, the more parsimonious explanation is a **power difference**, not a true regime effect: the
down-week group has fewer observations (118 vs 138) and — visible in its much wider confidence interval
([−8.96, +49.51] vs up-week's tighter [+8.91, +47.54]) — more dispersion, both of which push its own p-value
above 0.05 despite a broadly similar underlying point estimate.

**Established fact**: this conditioning check does not identify a specific regime (by prior-week trend) in
which the Monday-RTH effect concentrates or disappears — the effect looks broadly present regardless of whether
the prior week trended up or down, which is itself mildly reassuring evidence against "the pooled effect is
secretly a pure up-week (or down-week) phenomenon being averaged with an offsetting null in the other regime."

## 3. Disposition

**Neither the continuation story nor the reversal story (§2 of the pre-registration) is confirmed** — the data
doesn't cleanly support either predicted direction over the other, since both groups point the same way. Closed
as inconclusive-but-informative (RESEARCH_RULES.md §6's honest-disclosure standard for a result that is neither a clean
positive nor a clean negative). Does not change the Monday-RTH effect's own status in any way — its core open
item (independent statistical confirmation) is untouched by this conditioning check, per the same logic as
every prior regime-conditioning trial this session.

## 4. Variant budget

Trial logged: `hypothesis_id="H_YY_monday_rth_weekly_trend_conditioning"`, trial_id 79, phase 6. Genuine MNQ
trial count now **76 of 85, 9 remaining.**
