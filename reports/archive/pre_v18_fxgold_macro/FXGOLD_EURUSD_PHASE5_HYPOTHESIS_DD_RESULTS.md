# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis DD Results: University of Michigan Consumer Sentiment — Growth-Expectations/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_DD_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed in BOTH blocks, but weak throughout, a materially more internally consistent shape than USD/JPY-HH's own within-hypothesis sign flip

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `umcsent_change` vs. forward monthly EUR/USD return.

r=−0.0434, p=0.5780 — correctly signed (predicted negative) but weak, not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=−0.0532, p=0.7613 — correctly signed, closely matching the development block's own point estimate in both
sign and rough magnitude, but likewise far from significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Unlike USD/JPY-HH's own within-hypothesis sign flip (dev wrong-signed, validation correctly signed), EUR/USD
shows the same (correctly predicted) sign in both blocks** — a weak but internally consistent lean, not a
reversal. Neither block clears significance, so this remains an uninformative null under the frozen two-gate
rule, but the directional consistency across two very differently-sized samples (n=167 vs. n=35) is a mildly
more encouraging shape than a genuine sign flip would be, disclosed honestly without being overstated.

Not chased into a further hypothesis this round (RESEARCH_RULES.md 0.7). A GBP/USD replication (Hypothesis EE) is the
natural next step to complete the 3-pair picture for this family.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=30`. **EUR/USD variant budget: 30 of 40 used,
10 remaining.**
