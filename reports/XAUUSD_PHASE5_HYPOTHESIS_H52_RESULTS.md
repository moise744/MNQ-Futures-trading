# XAU/USD Phase 5 — Hypothesis H52 Results: Joint GVZ + Gold's Own Trailing Range Model

**Decision: ★ SUPPORTED ★** — both predictors remain independently significant, in BOTH blocks, directly
answering H51's own explicitly-named open question: GVZ and gold's own trailing realized range carry
genuinely independent forward-predictive information, neither substantially subsumes the other. Self-test
passed after one fixture correction (caught and fixed before touching real data — see below). Executed
exactly as pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H52_PREREGISTRATION.md`; nothing was
adjusted after seeing either result.

## A genuine self-test bug, caught and fixed before any real data was touched (RESEARCH_RULES.md 0.7)

The first self-test fixture built `range_t` and `range_(t+1)` as two independently-drawn synthetic arrays,
overwriting part of the underlying daily series in a way that silently corrupted `range_t` for every row
after the first — an internally inconsistent construction, since a real daily-range series' own value at
position *i* must simultaneously serve as `range_t` for one panel row and `range_(t+1)` for the row before
it. This is a bug in the TEST FIXTURE, not in `build_joint_panel`'s own real logic (confirmed by the fixed
test's own row0 assertions passing both before and after the fix). Rebuilt as a genuinely sequential
synthetic series (each day's range computed forward from the prior day's own range plus that day's own GVZ
value), which recovers the correct positive sign on both coefficients cleanly. Full detail in the script's own
`_self_test` docstring.

## Result

**Gate 1 (dev, 2008-06-03 → 2018-12-31, n=2,663)**: gvz_z coef=+3.1134, p=0.0000; range_z coef=+3.1517,
p=0.0000; R²=0.1892. **PASS — both predictors independently significant.**

**Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind, n=1,009, frozen dev z-score parameters)**:
gvz_z coef=+8.4473, p=0.0000; range_z coef=+2.2295, p=0.0000; R²=0.2493. **PASS — both predictors remain
independently significant.**

**Overall: ★ SUPPORTED ★.** The joint model's own R² (0.19 dev, 0.25 validation) exceeds either individual
predictor's own implied r² in both blocks (H50 alone: r²≈0.14 dev / 0.23 validation; H51 alone: r²≈0.17 dev /
0.12 validation) — genuine incremental value from combining the two, not merely restating one of them.

## A genuinely notable, disclosed asymmetry between blocks

GVZ's own coefficient more than doubles from dev to validation (+3.11 → +8.45), while gold's own trailing-
range coefficient shrinks somewhat (+3.15 → +2.23) — a shift in relative predictive weight between the two
predictors across periods, not a stable 50/50 split throughout. Both remain independently significant
throughout, so this does not affect the SUPPORTED disposition, but it is disclosed honestly rather than
described as a perfectly stable joint relationship — mirroring the kind of dev/validation coefficient-weight
shift already documented for the MNQ track's own analogous joint model (Hypothesis OOOOOO).

## What this resolves

Directly answers H51's own explicitly-named open question: **GVZ (the options market's own priced expectation)
and gold's own recent realized behavior are complementary, not redundant, information sources for forecasting
gold's own forward range.** This is now this track's strongest volatility-forecasting construction, and the
direct analogue of the MNQ track's own Hypothesis BBBBB (which similarly confirmed VIX and MNQ's own trailing
range as jointly incremental) — reached independently, on XAU/USD's own evidence, never assumed from the MNQ
precedent.

## What does not change

H50's and H51's own frozen SUPPORTED dispositions are unaffected — this is a new, additive question, not a
reopening of either (RESEARCH_RULES.md 0.7/0.22). The track's own reserved holdout (2023-01-01 → 2026-08-07) remains
untouched.

## XAU/USD variant budget

Logged as trial `H52_gvz_own_range_joint_model_xauusd` (trial_id 54) in
`reports/xauusd_variant_budget_log.jsonl`. **XAU/USD variant budget: 53 of 65 used, 12 remaining.**
