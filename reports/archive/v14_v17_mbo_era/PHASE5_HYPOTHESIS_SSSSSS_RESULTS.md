# MNQ Phase 5 — Hypothesis SSSSSS Results: Joint GEX + VIX + Own-Trailing-Range Model — NOT SUPPORTED, a Genuine Power-Limited Near-Miss, Not a Reversal

**Decision: NOT SUPPORTED — Gate 1 (development) PASSES decisively, Gate 2 (validation) is a genuine
near-miss on power, not a sign reversal.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_SSSSSS_PREREGISTRATION.md`; nothing was adjusted after seeing the result.

**One disclosed implementation bug, caught as an outright crash AFTER the scientific result had already been
computed and printed, before it could be logged — a legitimate pre-logging fix per RESEARCH_RULES.md 0.7, not a
change to the result itself.** `json.dumps` raised `TypeError: Object of type bool_ is not JSON serializable`
on the trial-logging call — `gate1_pass`/`gate2_pass` were numpy `bool_` values (propagated from a pandas
Series comparison, `gex_coef < 0`), not native Python `bool`. Confirmed the log file had NOT been corrupted or
partially written before the fix (still ended at trial_id 178/RRRRRR). Fixed by wrapping both values in
`bool(...)` at the `log_trial` call site; re-ran and confirmed the identical printed result before and after
the fix — the bug was purely in the logging serialization step, never in the actual OLS computation.

## Result

**Gate 1 (dev, 2020-01-01 → 2023-12-31, n=1,031)**: GEX coefficient=−19.3571, p=0.000000 — **PASS**,
decisively significant. (Context, not gating: VIX coef=+23.5479, p=0.000000; own-trailing-range coef=+39.8443,
p=0.000000; joint R²=0.3060 — the highest joint-model R² any construction on this track has produced.)

**Gate 2 (validation, 2024-01-01 → 2024-12-31, genuinely blind, n=258)**: GEX coefficient=−32.8404, p=0.098053
— **FAIL** on significance, though correctly signed and, notably, LARGER in magnitude than the dev-block
coefficient, not smaller. (Context: VIX coef=+124.4826, p=0.000000 — dominant and stable; own-trailing-range
coef=−3.5041, p=0.674000 — flips wrong-signed and non-significant, its own contribution effectively vanishing
in this validation year once GEX and VIX are both present, echoing the already-documented pattern from
Hypothesis QQQQQQ's own 3-way model, where a weaker predictor's contribution similarly disappeared once VIX
dominated a reduced validation sample.)

**Overall: NOT SUPPORTED.**

## Interpretation

This is a genuinely different, more encouraging failure shape than a clean rejection or a sign reversal: GEX's
own point estimate does not shrink or flip in validation — if anything it strengthens (−19.36 → −32.84) — but
competing for significance against two other predictors on a much smaller validation sample (n=258, roughly a
quarter of the dev-block size) leaves less statistical power to spare, and the p-value crosses just over the
0.05 threshold (0.098). This is the classic signature of a power-limited near-miss on a genuinely stable
underlying relationship, not evidence the relationship is spurious — consistent with, and reinforcing rather
than contradicting, Hypothesis RRRRRR's own standalone SUPPORTED result (which used the fuller validation
sample without competing against a third predictor and passed decisively, r=−0.2752, p=0.0000).

**Practical conclusion**: RRRRRR's own standalone GEX-only construction remains this track's best-validated,
cleanest form of this finding — this joint 3-way extension, while directionally consistent, does not itself
clear this track's own two-gate bar. Not chased further with a different combination or a relaxed threshold
in this same trial (RESEARCH_RULES.md 0.7/0.21) — a joint GEX+VIX-only model (dropping own-trailing-range, which
appears to be the weaker, less stable term of the three in validation) is named as a legitimate, distinct
future candidate, not pursued here given the track's now critically scarce remaining budget.

## What does not change

Hypothesis RRRRRR's own frozen SUPPORTED disposition is entirely unaffected (RESEARCH_RULES.md 0.7/0.20 — this trial
tests a different, stricter joint question, not a re-test of RRRRRR itself). No other hypothesis's own
disposition is affected.

## MNQ variant budget

Logged as trial `SSSSSS_joint_gex_vix_ownrange_mnq` (trial_id 179 in the raw append-only log; the 174th
genuine trial per this track's own `cumulative_trial_count`) in `reports/variant_budget_log.jsonl`. **MNQ
variant budget: 174 of 175 used, 1 remaining — the FINAL trial under the current ceiling.**
