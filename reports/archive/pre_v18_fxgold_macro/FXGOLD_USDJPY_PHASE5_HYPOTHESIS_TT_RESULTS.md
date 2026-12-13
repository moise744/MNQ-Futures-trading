# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis TT Results: NOT SUPPORTED — Consistently Wrong-Signed on Both Gates, Weak

**Frozen pre-registration**: `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_TT_PREREGISTRATION.md`. Nothing in this
construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_fxgold_usdjpy_tt_m2_money_supply_growth.py`. Trial 46, `FXGOLD_USDJPY_TT_m2_money_
supply_growth`.

| Gate | Block | n | r | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2008-2021) | 167 | +0.0595 | 0.4452 | wrong-signed, not significant — **FAIL** |
| 2 | Validation (2022-2024) | 35 | +0.1322 | 0.4489 | wrong-signed, same direction — **FAIL** |

**Overall: NOT SUPPORTED.**

## Interpretation

The classic quantity-theory direction (faster M2 growth → dollar devaluation pressure → USD/JPY falls) is not
supported — if anything, the point estimate leans the *opposite* way in both blocks, though far too weakly to
be more than a directionally-consistent (not significant) lean. Consistent with the pre-registration's own
disclosed counter-mechanism (M2 growth spikes have historically coincided with, not opposed, dollar-strength
episodes — most notably 2020's own simultaneous M2 surge and initial COVID dollar-liquidity-crunch rally) —
this trial's own weak positive lean is directionally consistent with that counter-story, though far too weak
and too far from significance to constitute independent evidence for it (RESEARCH_RULES.md 0.7 — not chased into a
same-round sign-flip re-specification). Genuinely different from the OO/PP/QQ/RR/SS discount-rate family this
stretch: those were mostly clean nulls or sign flips; TT shows a weak but internally consistent lean in the
theoretically-anticipated counter-direction.

## Disposition

NOT SUPPORTED. Does not reopen any prior hypothesis (RESEARCH_RULES.md 0.22 — first formal test of this predictor).

**USD/JPY variant budget: 46 of 50 used, 4 remaining.**
