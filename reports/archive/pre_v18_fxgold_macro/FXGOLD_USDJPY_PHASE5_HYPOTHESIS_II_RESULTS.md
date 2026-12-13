# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis II Results: Retail Sales Growth — Consumer-Spending/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_II_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed in both blocks, weak on development, a genuine (if underpowered) near-miss on validation

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `rsafs_growth` vs. forward monthly USD/JPY return.

r=+0.0375, p=0.6308 — correctly signed (predicted positive) but weak, not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=+0.2610, p=0.1299 — correctly signed, a **materially larger point estimate** than the development block's
own, and the strongest single point estimate of this session's own discount-rate-channel survey/hard-data
family (UMCSENT, ICSA, RSAFS) — but on a small sample (n=35), still short of the α=0.05 bar.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A genuine, correctly-signed lean in both blocks, strengthening rather than reversing between development and
validation** — a materially more encouraging shape than either UMCSENT's own within-hypothesis sign flip
(Hypothesis HH) or ICSA's own uniformly weak result (Hypothesis EE). Per the frozen two-gate rule, Gate 1's own
failure means this remains NOT SUPPORTED regardless of Gate 2's own more promising shape — not rescued, and
not re-specified after the fact (RESEARCH_RULES.md 0.7). The validation-block near-miss is disclosed honestly as a
genuinely interesting, underpowered result, not elevated to a claim.

Not chased into a further hypothesis this round. A cross-pair replication (EUR/USD, GBP/USD) is the natural
next step to test whether this pattern generalizes, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=34`. **USD/JPY variant budget: 34 of 40 used,
6 remaining.**
