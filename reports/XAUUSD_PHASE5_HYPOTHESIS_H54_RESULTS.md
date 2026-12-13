# XAU/USD Phase 5 — Hypothesis H54 Results: 3-Way Joint GVZ + Own-Range + VIX Model

**Decision: NOT SUPPORTED — Gate 1 (development block) FAILS decisively, but this is a genuinely
informative negative result, not a wasted trial: VIX's own coefficient does not merely lose significance
once GVZ and gold's own range are both present — it REVERSES sign and stays significant.** Self-test passed
cleanly on the first run — no bug. Executed exactly as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H54_PREREGISTRATION.md`; nothing was adjusted after seeing the result.

## Result

**Gate 1 (dev, 2008-06-03 → 2018-12-31, n=2,663)**:

| Predictor | Coefficient | p |
|---|---|---|
| gvz_z | +4.2411 | 0.0000 |
| range_z | +3.0034 | 0.0000 |
| **vix_z** | **−1.2425** | **0.0030** |

R²=0.1919. **FAIL** — vix_z is both wrong-signed (negative, not the positive relationship H53 found
standalone) and independently significant, not merely non-significant.

**Per the frozen pre-registration, Gate 1's failure means the validation block is correctly NOT touched** —
it remains genuinely blind and available for any future, freshly-motivated hypothesis. **Overall: NOT
SUPPORTED.**

## Interpretation — completes, and answers, this track's own volatility-forecasting thread

This directly resolves the question H53's own results explicitly left open ("whether VIX adds anything
*incremental* once GVZ and gold's own range are already in the model"). **The answer is decisive: it does
not add positive incremental value — once GVZ and gold's own trailing range are both controlled for, VIX's
own residual relationship with gold's forward range is not merely absent, it is significantly negative.**

The most parsimonious, disclosed-as-plausible-not-proven explanation: VIX's own standalone positive
relationship with gold's forward range (H53) is substantially explained by VIX's own correlation with GVZ
and/or gold's own recent realized range (both are themselves volatility measures, plausibly moving together
during genuine broad risk-off episodes) — once that shared variance is absorbed by the two stronger,
gold-specific predictors, whatever remains uniquely attributable to VIX runs the other way. This mirrors, in
spirit though not exact shape, the MNQ track's own analogous 3-way extension (Hypothesis QQQQQQ), where a
third predictor's own marginal contribution similarly collapsed once two stronger predictors were already
present — reached independently here, on XAU/USD's own evidence, not assumed to replicate that outcome.

## What this does and does not close

**H52's own 2-way joint model (GVZ + gold's own range) remains this track's strongest, cleanest
volatility-forecasting construction** — unaffected by this result, and not improved upon by adding VIX. H53's
own standalone SUPPORTED finding (VIX alone does carry real forward-predictive content) is also unaffected —
this trial does not reopen or falsify it, it answers a different, additive question (whether VIX's own
information is *incremental* to two specific other predictors, not whether VIX's own standalone relationship
is real). **This is a natural, disciplined stopping point for the multi-predictor magnitude-forecasting
thread on this track** — H50→H51→H52→H53→H54, four SUPPORTED findings and one genuinely informative NOT
SUPPORTED completion, mirroring the shape of the MNQ track's own analogous thread (XXXX→AAAAA→BBBBB→
NNNNNN→PPPPPP→OOOOOO→QQQQQQ) closely, though reached entirely on XAU/USD's own independent evidence.

## What does not change

H50's, H51's, H52's, and H53's own frozen dispositions are all unaffected — this is a new, additive question,
not a reopening of any of them (RESEARCH_RULES.md 0.7/0.22). The track's own reserved holdout (2023-01-01 →
2026-08-07) remains untouched, and — since Gate 1 failed — was never at risk of being touched by this trial's
own design regardless.

## XAU/USD variant budget

Logged as trial `H54_gvz_own_range_vix_joint_model_xauusd` (trial_id 56) in
`reports/xauusd_variant_budget_log.jsonl`. **XAU/USD variant budget: 56 of 65 used, 9 remaining.**
