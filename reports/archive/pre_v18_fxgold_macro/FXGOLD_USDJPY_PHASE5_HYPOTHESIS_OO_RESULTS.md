# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis OO Results: NOT SUPPORTED — Weak Correlation, Within-Hypothesis Sign Flip

**Frozen pre-registration**: `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_OO_PREREGISTRATION.md`. Nothing in this
construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_fxgold_usdjpy_oo_housing_starts_growth.py`. Trial 41 on this pair's own ledger,
`FXGOLD_USDJPY_OO_housing_starts_growth`.

| Gate | Block | n | r | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2008-2021) | 167 | +0.0956 | 0.2192 | correctly signed, not significant — **FAIL** |
| 2 | Validation (2022-2024) | 35 | −0.1743 | 0.3165 | **wrong-signed**, not significant — **FAIL** |

**Overall: NOT SUPPORTED.**

## Interpretation

A clean, uninformative null across both gates, joining the same within-hypothesis sign-flip pattern already
documented for several of this track's own calendar/macro-predictor families (e.g. Hypotheses M and Q) —
correctly signed but weak on development, then reversing (also weak) on validation. Neither gate shows a
genuine near-miss; the point estimates themselves are small in both blocks. Housing starts growth carries no
detectable forward-predictive relationship with USD/JPY at this monthly-resolution construction.

**Consistent with, not contradicting, EUR/USD-FF's own already-closed NOT SUPPORTED disposition for the
identical predictor** (a different pair, on its own merits per RESEARCH_RULES.md 0.12 — not treated as confirming
evidence, since EUR/USD's own result was also a clean null on its own terms, not a near-miss). Combined, two
of the three major USD pairs have now been tested for this predictor (EUR/USD, USD/JPY, both NOT SUPPORTED);
a GBP/USD replication is named as the natural next step to complete the three-pair picture, not performed in
this same round (RESEARCH_RULES.md 0.19).

## Disposition

NOT SUPPORTED. Does not reopen EUR/USD-FF's own frozen disposition (RESEARCH_RULES.md 0.22).

**USD/JPY variant budget: 41 of 50 used, 9 remaining.**
