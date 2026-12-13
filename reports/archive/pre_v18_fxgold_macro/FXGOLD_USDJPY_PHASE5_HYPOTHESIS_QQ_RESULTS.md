# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis QQ Results: NOT SUPPORTED — Weak Correlation, Within-Hypothesis Sign Flip

**Frozen pre-registration**: `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_QQ_PREREGISTRATION.md`. Nothing in this
construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_fxgold_usdjpy_qq_jolts_quits_rate.py`. Trial 43, `FXGOLD_USDJPY_QQ_jolts_quits_
rate`.

| Gate | Block | n | r | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2008-2021) | 167 | +0.0800 | 0.3042 | correctly signed, not significant — **FAIL** |
| 2 | Validation (2022-2024) | 35 | −0.1279 | 0.4639 | **wrong-signed**, not significant — **FAIL** |

**Overall: NOT SUPPORTED.**

## Interpretation

The same within-hypothesis sign-flip pattern already seen for Hypothesis OO (Housing Starts) this round —
correctly signed but weak on development, reversing (also weak) on validation. Neither gate is a genuine
near-miss. JOLTS Quits Rate carries no detectable forward-predictive relationship with USD/JPY at this
monthly-resolution construction. Consistent with (not confirming) EUR/USD-HH's own already-closed NOT
SUPPORTED disposition for the identical predictor (also wrong-signed and weak, on its own merits, RESEARCH_RULES.md
0.12).

**A pattern worth noting across this round's three USD/JPY trials so far (OO/PP/QQ)**: none shows any hint of
the real-economy discount-rate-channel relationship this family has occasionally found elsewhere (e.g. the
already-SUPPORTED FOMC/rates-family results) — two clean nulls (PP consistently wrong-signed, QQ a sign flip)
and one sign flip (OO). Not itself a conclusion about the broader family, since each predictor stands on its
own evidence (RESEARCH_RULES.md 0.12), but disclosed as an honest observation for this specific batch.

Not chased with a different lag or transformation in response (RESEARCH_RULES.md 0.7).

## Disposition

NOT SUPPORTED. Does not reopen EUR/USD-HH's own frozen disposition (RESEARCH_RULES.md 0.22).

**USD/JPY variant budget: 43 of 50 used, 7 remaining.**
