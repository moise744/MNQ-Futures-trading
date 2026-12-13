# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis KK Results: Industrial Production — Manufacturing-Activity/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_KK_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed and weak on development, correctly signed but weak on validation, a within-hypothesis sign flip

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `indpro_growth` vs. forward monthly USD/JPY return.

r=−0.0335, p=0.6677 — **wrong-signed** (predicted positive), not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=+0.2032, p=0.2416 — correctly signed, a moderate point estimate, but not significant and materially weaker
than Hypothesis II's (RSAFS) own comparable validation-block result (r=+0.2610, p=0.1299).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation and decision on cross-pair replication

**A within-hypothesis sign flip, joining the same pattern already documented for UMCSENT (Hypothesis HH) and
this track's own pure calendar-effect family (Hypotheses M, Q)** — a materially weaker, less internally
consistent shape than RSAFS's own (Hypothesis II), which showed a clean, unidirectional lean strengthening from
development to validation. Given (a) this result's own comparative weakness relative to the other predictors
already tested in this family, and (b) USD/JPY's own now-scarce remaining budget (4 of 40 remaining after this
trial), **a cross-pair replication on EUR/USD and GBP/USD is deliberately NOT pursued this round** — spending
two of their own remaining trials to replicate a result weaker than several already-closed nulls in the same
family would not be a well-motivated use of budget, consistent with this track's own standing discipline
against manufacturing trials merely to fill headroom (RESEARCH_RULES.md 0.21).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=36`. **USD/JPY variant budget: 36 of 40 used,
4 remaining.**
