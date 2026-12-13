# D2N Trade-Level MAE/MFE Analysis

**Status: genuinely favorable, and consistent across both independently-available periods.** MFE/MAE ratio 1.28 in 2020, 1.36 in 2026 — close to each other despite coming from entirely separate data windows, and comfortably inside the range this project's own strongest candidates have shown (`MNQ_CAA1` ≈1.09–1.14; the streak-monotonic-body-reversal candidate ≈1.46–1.55). This closes the one gap explicitly flagged as outstanding in `reports/MBO_D2N_2026_OOS_TEST.md` before any formal-registration case for D2N could even be considered. D2N's own entry/exit rule remains entirely unmodified — this is descriptive trade-level diagnostics only, not a stop-design proposal.

Script: `scripts/mbo_d2n_mae_mfe_evidence_gathering.py`. Data: `reports/_mbo_cache/d2n_mae_mfe.csv` (n=36 of 36, no missing data).

## 1. What this measures

D2N holds for a single RTH session (enter ~10:00 ET, flat at that session's own close). MFE (maximum favorable excursion) and MAE (maximum adverse excursion) are measured from real per-minute high/low bars, from the entry bar through the session's own close — the concrete data any real stop-loss design would need (Part I §15/§16), not yet built here.

**Sanity check**: since D2N has no stop of its own, MFE must be at least as large as the final realized gain on every winning trade — confirmed at 100% across all 36 trades, both periods, before trusting anything else.

## 2. Results

| period | n | mean MFE | median MFE | mean MAE | median MAE | MFE/MAE ratio | max single-trade MAE |
|---|---|---|---|---|---|---|---|
| 2020 | 23 | +137.3 | +101.8 | +107.2 | +65.8 | **1.281** | 318.2 |
| 2026 (genuine OOS) | 13 | +213.2 | +204.0 | +156.6 | +139.0 | **1.362** | 314.8 |
| Combined | 36 | +164.8 | +115.2 | +125.1 | +98.1 | **1.317** | 318.2 |

**The ratio is close between the two periods (1.28 vs. 1.36) despite them being entirely separate data windows** — the same reassuring shape as D2N's own already-established point-estimate consistency (2026's own gross mean was actually *larger* than 2020's, per `reports/MBO_D2N_2026_OOS_TEST.md`) and the robustness sweep's own 20/20 sign consistency (`reports/MBO_D2N_ROBUSTNESS_SWEEP.md`). Every piece of independent diligence run on D2N this session points the same direction.

**Max single-trade MAE is essentially identical across periods** (318.2pt in 2020, 314.8pt in 2026) — a genuinely stable worst-case figure, not one period producing a wild outlier the other doesn't share.

## 3. Classification

Not itself a hypothesis test — this is descriptive Stage-1-style trade-level evidence (Part I §15), reported to inform, not replace, any future Stage 2 stop/sizing design. **D2N's own classification remains PROMISING/EXPLORATORY**, but its own evidentiary record is now materially more complete: genuine out-of-sample confirmation (same-signed, combined p=.026), clean parameter-robustness (20/20 sign-consistent), no discrimination found from real order flow (meaning the pure-OHLC construction already captures what there is to capture, not a weakness), and now a favorable, cross-period-consistent MFE/MAE shape.

## 4. What is still missing before any formal-registration case

Per this project's own standing discipline, a favorable descriptive MFE/MAE shape does not by itself constitute a stop/sizing design, cost realism check specific to this construction (the OOS report already checked cost and found it immaterial, ~2% of the gross edge), CPCV/PBO, or — most importantly — the fact that D2N's own origin as a post-hoc decomposition cell (`scripts/hs_daytrading_stage5_decompose.py`) was explicitly labeled "not adoptable without a fresh frozen test" at the time it was found. None of that has changed. This report closes one specific, previously-flagged gap; it does not by itself clear the bar for formal pre-registration, which remains an explicit owner decision.
