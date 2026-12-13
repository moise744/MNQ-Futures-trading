# Phase 5 — Hypothesis VV Results: Quarter-End Window-Dressing Effect — NOT SUPPORTED

**Result: NOT SUPPORTED**, exactly per the frozen decision rule in `reports/PHASE5_HYPOTHESIS_VV_PREREGISTRATION.md`.
Full console output and script: `scripts/phase5_hypothesis_vv_quarter_end_window_dressing.py`.

## 1. What was tested

15 quarter-end occurrences (last 3 trading days of each calendar quarter), 2020–2023 development block — one
cumulative-return bet per occurrence, exactly as pre-registered, with the small-sample caveat disclosed
in advance.

## 2. Result

n=15, mean=+12.18 pt, **p=0.8512**, CI=[−141.53, +154.92]. Not significant, and the confidence interval is
enormous — this test is genuinely, decisively underpowered, exactly as the pre-registration anticipated. The
regime breakdown makes this concrete: 2020 (+79.50), 2021 (−91.69), 2022 (−177.75), 2023 (+314.17, the only
individually "significant" year at n=3 — a result that should not be trusted on its own, since a 3-observation
bootstrap significance test is close to meaningless). The year-to-year variance dwarfs any central tendency.

## 3. Interpretation

**Established fact**: with only 15 independent quarter-end events available in a 4-year sample, this test
cannot distinguish a real effect from noise — the wide CI and wildly unstable year-by-year breakdown are the
signature of an underpowered test, not evidence the mechanism is absent. This is explicitly **not** resolved
either way, consistent with how Hypothesis OO's own thin-sample turn-of-month result was characterized, and
consistent with the pre-registration's own upfront caveat.

## 4. Disposition

**Closed as NOT SUPPORTED / inconclusive-underpowered (RESEARCH_RULES.md 0.17 Category A).** Not pursued further —
resolving the power question would require either a much longer sample period (this project's MNQ corpus is
fixed at 2020–2025) or pooling across a related, higher-frequency proxy, neither of which is a well-motivated
next step absent new evidence (0.21).

## 5. Variant budget

Trial logged: `hypothesis_id="H_VV_quarter_end_window_dressing"`, trial_id 76, phase 5. Genuine MNQ trial count
now **73 of 75, 2 remaining.**
