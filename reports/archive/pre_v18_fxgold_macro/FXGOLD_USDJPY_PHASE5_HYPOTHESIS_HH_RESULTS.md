# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis HH Results: University of Michigan Consumer Sentiment — Growth-Expectations/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed and weak on development, correctly signed but weak on validation, a within-hypothesis sign flip

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `umcsent_change` vs. forward monthly USD/JPY return.

r=−0.0659, p=0.3976 — **wrong-signed** (predicted positive), not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=+0.0836, p=0.6331 — correctly signed but weak, far from significance, and on a small sample (matching every
other monthly-resolution hypothesis this track has run, e.g. Hypothesis Y's own comparable n=35).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A within-hypothesis sign flip, joining the same pattern already documented for this track's own pure
calendar-effect family (Hypothesis M's turn-of-month test, Hypothesis Q's Monday-effect test)** — neither
block shows a real, consistent relationship, and the two blocks don't even agree with each other on which
direction a genuine effect might lean, consistent with no real signal being present rather than a real but
underpowered one.

No evidence supports the growth-expectations/discount-rate mechanism tested here — consumer sentiment's own
month-over-month change does not carry detectable 1-month-forward information for USD/JPY at this
construction. A cross-pair replication (EUR/USD, GBP/USD) is named as the natural next step, not performed
this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=33`. **USD/JPY variant budget: 33 of 40 used,
7 remaining.**
