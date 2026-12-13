# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis EE Results: University of Michigan Consumer Sentiment — Growth-Expectations/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — the third and final leg of this replication, wrong-signed in development, correctly signed but weak in validation, completing a genuinely three-way-divergent picture

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `umcsent_change` vs. forward monthly GBP/USD return.

r=+0.0489, p=0.5306 — **wrong-signed** (predicted negative), weak, not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=−0.0797, p=0.6492 — correctly signed, the largest-magnitude point estimate of the three pairs' own
validation-block results, but far from significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation — completing a genuinely three-way-divergent picture for this family

**No two of the three pairs share the same shape**: USD/JPY-HH (wrong-signed in dev, correctly-signed-but-weak
in validation); EUR/USD-DD (correctly signed in both blocks, weak throughout, the most internally consistent
of the three); GBP/USD-EE (wrong-signed in dev, correctly-signed-but-weak in validation, matching USD/JPY-HH's
own within-hypothesis sign-flip shape rather than EUR/USD-DD's own consistent one). No pair reaches anything
resembling a genuine near-miss on either gate. The UMCSENT growth-expectations/discount-rate channel shows no
detectable 1-month-forward predictive content for any of the three major USD pairs tested at this construction.

No hypothesis's own disposition changes as a result of this synthesis (RESEARCH_RULES.md 0.7/0.20 — cross-pair
synthesis, not a reopening).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=31`. **GBP/USD variant budget: 31 of 40 used,
9 remaining.**
