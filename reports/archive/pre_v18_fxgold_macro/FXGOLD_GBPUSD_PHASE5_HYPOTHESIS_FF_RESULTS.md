# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis FF Results: Retail Sales Growth — Consumer-Spending/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED — the third and final leg of this replication, wrong-signed near-miss on development, correctly-signed near-miss on validation, completing a genuinely consistent "dev-fails/validation-leans" shape across all three pairs**

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `rsafs_growth` vs. forward monthly GBP/USD return.

r=+0.1287, p=0.0975 — **wrong-signed** (predicted negative), a genuine near-miss on the wrong side.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=−0.3062, p=0.0736 — correctly signed, a genuine near-miss, intermediate in strength between USD/JPY-II's own
(r=+0.2610, p=0.1299) and EUR/USD-EE's own decisively significant result (r=−0.4194, p=0.0121).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation — completing a genuinely consistent cross-pair validation-block signature

**A completed three-pair table for this predictor shows every pair's own validation-block correlation
correctly signed**, with a clean, monotonic ordering by pair: USD/JPY (weakest, r=+0.2610), GBP/USD
(intermediate, r=−0.3062), EUR/USD (strongest and independently significant, r=−0.4194). Development blocks
are less consistent (USD/JPY correctly signed but weak; EUR/USD and GBP/USD both wrong-signed near-misses) —
but the validation-block pattern's own consistency across all three structurally different pairs is genuinely
notable, distinct from most of this track's other macro-predictor families (which typically show a genuine
three-way divergence with no shared pattern). A future pooled cross-pair Stouffer meta-analysis (matching this
track's own established precedent, Hypotheses T and DD) is named as a well-motivated next step to formally
test whether the combined validation-block evidence clears significance as a whole — not performed in this
same round per RESEARCH_RULES.md 0.7's discipline against immediately chasing a pattern just observed.

No hypothesis's own disposition changes as a result of this synthesis (RESEARCH_RULES.md 0.7/0.20 — cross-pair
synthesis, not a reopening).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=32`. **GBP/USD variant budget: 32 of 40 used,
8 remaining.**
