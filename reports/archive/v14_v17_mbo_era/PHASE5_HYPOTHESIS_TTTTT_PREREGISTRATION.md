# Phase 5 — Hypothesis TTTTT Pre-Registration: Rolling-Baseline-Normalized Joint VIX + Opening-Range Model

**Status: FROZEN before any 2024 validation-block result is seen (RESEARCH_RULES.md 0.20).** Trial 149 of the
declared 155 (7 remaining before this trial). **Owner-directed**: explicitly requested to be pre-registered
before testing, per the standing "investigate the rolling-baseline idea you mentioned, but preregister it
before testing" instruction (2026-08-24).

## 1. Motivation — directly fixing a diagnosed, disclosed problem, not a blind guess

The naive linear joint model (`joint_vix_opening_range_oos_validation.py`, RESEARCH_RULES.md v17.329) combined VIX and
opening-range via a simple OLS fit on absolute point values (`rest_range ~ opening_range + vix_z`), fit on dev
data only. Its own out-of-sample R² (1−SS_res/SS_tot = 0.0315) was *worse* than either individual signal
alone, even though the correlation between its own predictions and the actual outcome (r²=0.1337) was
reasonable — a diagnosed **calibration** failure, not a broken ranking signal. The most plausible explanation,
stated explicitly in that report: the dev block's own 2020 COVID-era volatility extremes inflate the fitted
coefficients' own absolute scale in a way that does not match 2024's own generally calmer regime.

**This hypothesis tests a direct, targeted fix**: instead of modeling absolute point values, normalize every
quantity (the outcome and both predictors) by its own trailing rolling baseline before fitting — expressing
everything in "relative to its own recent normal level" terms, which should automatically adapt to a regime
shift without requiring the dev-fixed intercept/scale to transfer unchanged.

## 2. Novelty check (RESEARCH_RULES.md 0.19/0.22)

**A genuinely new construction, not a re-test or a minor parameter tweak of the already-closed naive joint
model.** Normalizing by a rolling baseline is a materially different conceptual approach (RESEARCH_RULES.md 0.19: "a
conceptual or structural change... is a new hypothesis variant"), not a re-fit of the same model with a
different coefficient. The already-closed naive joint model's own frozen NOT-SUPPORTED-for-this-purpose
disposition is unaffected either way (RESEARCH_RULES.md 0.7) — this is not chasing that result by re-tuning it, it is
testing a distinctly different, pre-specified normalization approach the prior report explicitly named as the
next legitimate candidate.

## 3. Construction — frozen

- **Rolling window**: 20 trading days, strictly causal (using only the 20 trading days immediately preceding
  day `d`, never including day `d` itself — no lookahead). The first 20 trading days of the corpus (a
  disclosed "burn-in" period with no valid rolling baseline) are excluded from both dev and validation.
- **Normalized outcome**: `rest_range_ratio[d] = rest_range[d] / rolling_mean(rest_range, 20 days strictly
  before d)`.
- **Normalized predictor 1**: `opening_range_ratio[d] = opening_range[d] / rolling_mean(opening_range, 20
  days strictly before d)`.
- **Normalized predictor 2**: `vix_ratio[d] = vix_close[d] / rolling_mean(vix_close, 20 trading days strictly
  before d)` — a ratio-to-recent-average construction, replacing Hypothesis XXXX's own fixed-dev-mean/std
  z-score for internal consistency within this specific hypothesis (all three quantities normalized the same
  way) — this does not alter or reopen Hypothesis XXXX's own frozen z-score-based finding, which remains
  valid and unchanged on its own terms.
- **Model**: `rest_range_ratio ~ opening_range_ratio + vix_ratio` (OLS with a constant), fit on dev data only.
- **Predicted signs**: both predictors positive (a relatively larger-than-usual opening range or VIX level
  predicts a relatively larger-than-usual rest-of-day range).

## 4. Sample period and split

Dev block: 2020-01-01 to 2023-12-31 (minus the 20-day rolling-window burn-in at the very start of the
corpus). Validation block: 2024-01-01 to 2024-12-31 (the rolling baseline itself is already "warmed up" using
late-2023 data by the time 2024 begins, so no burn-in gap exists at the dev/validation boundary). 2025 holdout
untouched.

## 5. Decision rule — a genuine, falsifiable, pre-specified improvement bar

- **Gate 1 (dev block)**: both `opening_range_ratio` and `vix_ratio` must be individually significant (p<0.05)
  with the predicted positive sign, and the joint model's own dev R² must exceed 0.
- **Gate 2 (validation block, genuinely blind, the decisive gate)**: apply the frozen dev-fitted coefficients
  unchanged to 2024. **SUPPORTED requires the frozen model's own out-of-sample R² (1−SS_res/SS_tot, on the
  ratio scale) to both (a) exceed 0 (beat a trivial "always predict ratio=1" baseline) and (b) exceed 0.0315
  — the naive absolute joint model's own already-established, worse-than-either-individual-signal OOS R²** —
  a genuine, pre-specified bar for "did normalization actually fix the calibration problem," not merely "is
  the number positive." Reaching or exceeding VIX-alone's own OOS R² (0.1760) would be a strong result but is
  not itself the pass/fail bar — the pre-registered bar is a genuine improvement over the naive joint model's
  own already-known failure, stated explicitly so this is not moved after seeing the result.
- If Gate 1 fails → NOT SUPPORTED, validation not touched. If Gate 1 passes but Gate 2 fails → NOT SUPPORTED.

## 6. Self-test plan (before any real-data result is seen)

A synthetic boundary-case test verifying: (a) the rolling-baseline computation is strictly causal (a day's own
value is never included in its own baseline, and the baseline uses exactly the 20 preceding days, correctly
handling the burn-in exclusion); (b) the ratio construction is computed correctly (a day exactly at its own
rolling mean produces a ratio of 1.0); (c) the dev/validation split correctly carries the rolling baseline's
own warm-up across the boundary rather than resetting it.

## 7. Variant-budget logging

`hypothesis_id="H_TTTTT_rolling_baseline_joint_model_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`.
Trial 149 of 155.
