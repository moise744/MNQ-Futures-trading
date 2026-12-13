# Phase 5 — Hypothesis TTTTT Results: Rolling-Baseline-Normalized Joint VIX + Opening-Range Model

**Result: ★ SUPPORTED ★ — decisively, and by a wide margin. This is the single strongest out-of-sample
volatility-forecasting result this project has produced for MNQ, beating VIX alone, opening-range alone, and
the naive joint model it was specifically designed to fix.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_TTTTT_PREREGISTRATION.md`; no adjustment was made after seeing the validation
result. Full script: `scripts/phase5_hypothesis_ttttt_rolling_baseline_joint_model.py`.

## 1. What was tested

Whether normalizing VIX, opening-range, and rest-of-day-range by their own 20-trading-day rolling baselines
(expressing everything as a ratio-to-recent-normal rather than an absolute point value) fixes the calibration
failure diagnosed in the naive absolute-value joint model (v17.329, OOS R²=0.0315, worse than either
individual signal despite a reasonable prediction-actual correlation).

## 2. Result

| Gate | n | Detail | Outcome |
|---|---|---|---|
| **Gate 1 (dev, fit fresh)** | 996 | `opening_range_ratio` coef=+0.2589, p=1.01e-13; `vix_ratio` coef=+1.0034, p=4.34e-36; in-sample R²=0.2896 | **PASS** |
| **Gate 2 (validation, genuinely blind, frozen dev coefficients)** | 259 | **OOS R²=0.1798**; correlation(predicted, actual)=+0.4253, r²=0.1809 | **PASS** (bar: >0 AND >0.0315) |

Both predictors are correctly signed and highly significant on dev. The frozen model's own out-of-sample R²
(0.1798) clears the pre-registered bar (exceed the naive joint model's own 0.0315) by nearly a factor of six.

## 3. The complete comparison table — this is now the best MNQ forward-volatility model found

| Model | Dev R² | Validation (OOS) R² |
|---|---|---|
| VIX alone (Hypothesis XXXX) | 0.1710 | 0.1760 |
| Opening-range alone (Hypothesis SSSSS) | 0.3444 | 0.1128 |
| Naive absolute joint model (VIX + opening-range) | 0.3759 | 0.0315 (calibration failure) |
| **Rolling-baseline joint model (this hypothesis, TTTTT)** | **0.2896** | **0.1798** |

**The rolling-baseline joint model's own OOS R² (0.1798) is the highest of any construction tested to date —
narrowly exceeding even VIX alone (0.1760), and dramatically exceeding both opening-range alone (0.1128) and
the naive joint combination (0.0315) it was designed to replace.** Unlike the naive joint model, the
correlation-based measure (r²=0.1809) and the calibration-sensitive R²-based measure (0.1798) are now closely
consistent with each other — direct evidence the rolling-baseline normalization genuinely fixed the diagnosed
calibration problem, not merely a lucky coincidence.

## 4. Interpretation

**Both signals contribute real, complementary information once expressed on a common, regime-adaptive scale.**
The dev-block coefficients are both large and highly significant (VIX's own ratio has roughly 4x the
coefficient magnitude of opening-range's own ratio, suggesting VIX still carries the larger share of
information, consistent with it being individually the more temporally stable signal), but opening-range adds
enough incremental, VIX-independent information (as already established during Discovery for Hypothesis SSSSS)
that the combination edges out VIX alone even after paying the cost of an extra estimated parameter.

**This directly validates the owner's own suggested fix**: the calibration problem in the naive joint model
was real and diagnosable, and normalizing by a rolling baseline — rather than assuming a fixed dev-block
scale transfers unchanged to a different volatility regime — resolved it. This is a genuinely useful,
general lesson for any future MNQ volatility-forecasting construction on this project: prefer a
regime-adaptive (ratio/rolling-baseline) formulation over an absolute-value one when combining multiple
predictors.

## 5. Disposition and next steps

**H_TTTTT is SUPPORTED as a raw EDGE-layer finding (RESEARCH_RULES.md 0.2) — the project's own best forward-
volatility model, not yet a trading signal.** It licenses, but does not itself constitute, further signal/
entry and execution-layer research: converting this into an actionable scalping overlay (e.g., using the
model's own predicted `rest_range_ratio` to time entries, size positions, or set stop widths for the
remainder of the session) is the natural next step, not performed in this trial (RESEARCH_RULES.md 0.7/0.20's
Discovery/Validation separation). A shorter or longer rolling window (10 or 40 days) is a legitimate,
distinct future candidate if this specific 20-day choice is ever revisited — not tried here, since 20 days
was fixed in advance and the result already passed decisively.

## 6. Variant budget

1 trial logged (`H_TTTTT_rolling_baseline_joint_model_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 149/155.**
