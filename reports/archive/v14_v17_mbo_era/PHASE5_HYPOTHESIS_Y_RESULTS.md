# Phase 5 — Hypothesis Y Results: Weekly Return Short-Term Reversal on MNQ — FALSIFIED

**Result: FALSIFIED.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_Y_PREREGISTRATION.md`
— no definition, threshold, or decision rule was changed after seeing output. Full console output and script:
`scripts/phase5_hypothesis_y_weekly_reversal.py`.

## 1. What was tested

207 weekly observations (2020–2023 development block, full 4 years). Correlation between last week's return
and the current week's return, predicted negative (short-term reversal, per the classic Lehmann 1990 / Lo &
MacKinlay 1990 literature) — MNQ analog of XAU/USD Hypothesis H33.

## 2. Result

**Gate 1: not significant, though correctly signed.** r = **−0.0161**, 95% CI **[−0.1692, +0.1314]**,
**p = 0.7924**, n = 207. The point estimate is negative, matching the predicted reversal direction, but the
confidence interval is wide (consistent with only 4 years of weekly-resampled data) and comfortably spans
zero.

**Decision, applied exactly per the frozen rule: FALSIFIED** (p=0.7924 ≥ 0.05).

## 3. Interpretation

Consistent with XAU/USD's own H33 result (also falsified, nominally wrong-signed there): the classic
short-term reversal effect does not show up cleanly on MNQ's own weekly return series either. Unlike XAU/USD's
version, MNQ's point estimate is at least directionally consistent with the predicted reversal — but at n=207
(MNQ's shorter 4-year corpus vs. XAU/USD's 15.5-year one) this is a much weaker basis for any claim than
XAU/USD's own already-null result, and should be read as "no evidence found," not "reversal genuinely present
but small." Both tracks now agree: the general short-term reversal literature does not have obvious traction
on either instrument at the weekly horizon, on the specific evidence available.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different resampling anchor, block size, or a
monthly/2-week horizon instead of weekly would each be a new, separately-logged variant (0.19) — not pursued
here without a fresh, independent justification, and given both tracks now show the same non-result, this
specific template (short-term weekly reversal) is a reasonable candidate for deprioritization (0.21) absent a
genuinely new angle.

## 5. Variant budget

Trial logged: `hypothesis_id="H_Y_weekly_short_term_reversal"`, raw trial_id 52, phase 5. Genuine MNQ trial
count now **49 of the raised 55-trial budget — 6 remaining.**
