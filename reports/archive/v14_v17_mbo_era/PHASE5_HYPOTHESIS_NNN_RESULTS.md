# MNQ Phase 5 — Hypothesis NNN Results: NOT SUPPORTED (Gate 1 Failed) — But an Unregistered Observation Worth Naming

**Result: NOT SUPPORTED, per its own frozen decision rule — Gate 1 failed.** Executed exactly as pre-registered
in `reports/PHASE5_HYPOTHESIS_NNN_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_nnn_google_trends_fear.py`.

## 1. Result

Dev block (2020-2023), frozen top-quartile search-interest threshold (≥14.0):

| Metric | Value |
|---|---|
| Qualifying weeks (of 209 total) | 57 |
| Gate 1 correlation (search_interest level vs. trade return, predicted POSITIVE) | r=−0.1516, p=0.6190 |
| Gate 2 (sequential, n=57) mean edge | +131.6447 pts, **p=0.0260** |

**Gate 1 (dev correlation, predicted POSITIVE): FAIL — wrong sign, not significant.** Per this hypothesis's own
frozen decision rule (§3 of the pre-registration), all three gates are required; Gate 1 alone failing means the
hypothesis is NOT SUPPORTED regardless of Gate 2's own result. Per the pre-registration, the validation block
was correctly not touched.

## 2. An unregistered observation, named but explicitly not acted on (same discipline as PP→QQ)

**Gate 2's own result is striking on its own terms**: the simple, ungraded question "does MNQ show an
above-average forward-week return following ANY top-quartile fear-search week" is answered with a large,
nominally significant mean edge (+131.64pt, p=0.026, n=57) — a different, coarser question than Gate 1's own
"does the DEGREE of extremity within that subset predict the SIZE of the bounce" (which failed). Both can be
true simultaneously without contradiction: a real "any extreme fear week tends to bounce" group-level effect
can coexist with no meaningful "more fear, bigger bounce" dose-response relationship within that group.

**This is explicitly logged here as an unregistered observation, not elevated to a conclusion on this same
look** — matching the exact precedent this project already established for the Monday-effect thread (PP's own
unplanned +29.37pt/p=0.026 Monday observation was disclosed, not acted on, until QQ tested it fresh on
untouched data). Per RESEARCH_RULES.md 0.7, re-specifying this hypothesis's own decision rule now (e.g., dropping Gate
1 or redefining SUPPORTED as "Gate 2 alone") to rescue this result would be exactly the after-the-fact
p-hacking the frozen-rule discipline exists to prevent — not done here, in either direction.

**If this thread is ever picked back up**: a properly pre-registered, fresh test of the simpler, group-level
claim ("MNQ shows an above-average return in the week following ANY week whose fear-search interest exceeds a
frozen threshold, tested with no graded dose-response Gate 1 requirement") would need its own new hypothesis
ID, its own fresh look at the validation block (2024, untouched by this trial's own gate failure), and would
count as a new, additional variant-budget trial — not a free re-interpretation of this one's already-closed
result.

## 3. Interpretation

This is the fourth test this project has run of the broader "market-fear-extreme predicts a bounce" mechanism
category (after VIX spikes/III, the HYG/IEF credit-stress proxy, and AAII's own bearish extreme/MMM), and the
fourth to fail its own frozen decision rule — a consistent pattern across four independent measurements of
"fear" (options-implied volatility, credit-market stress, individual-investor self-reported sentiment, and now
public search-attention), each constructed differently, each finding no reliable, dose-graded extreme-reversal
signal for MNQ specifically. This is genuinely informative in aggregate, not merely four unrelated nulls.

## 4. Disposition

Closed, NOT SUPPORTED per its own frozen Gate 1 rule. Not chased with a different threshold, query term, or
gate structure per RESEARCH_RULES.md 0.7's discipline. The unregistered Gate 2 observation (§2) is disclosed, not
pursued further on this same look.

## 5. Variant budget

MNQ trial, spending 1 of 5 remaining. **MNQ track: 91 of 95 used, 4 remaining.**
