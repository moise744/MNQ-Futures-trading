# D2N — PBO (Probability of Backtest Overfitting) Diagnostic

**Status: favorably low PBO (0.20), but with an honest, disclosed nuance worth understanding, not glossing over.** "As-if" PBO, the same disclosed adaptation already used for `MNQ_CAA1` and the multi-day-HIGH-volume candidate: D2N's own CLV threshold (1/3) was chosen a priori, not via in-sample search, so a literal PBO does not strictly apply — this asks "if selection had occurred across the already-swept CLV-threshold family, how exposed would that search have been to picking a variant that only looks good in-sample."

Script: `scripts/mbo_d2n_pbo_check.py`.

## Method

5 CLV-threshold variants ({0.25, 0.30, 1/3, 0.40, 0.50}, entry bar fixed at the original ~10:00 ET — the robustness sweep already showed entry-bar choice barely matters), full pooled sample split into the same 6 chronological groups used for CPCV. For each of the 15 combinatorial 2-group holdout splits: pick whichever variant has the best mean return on the remaining 4 (training) groups, then check whether that same variant is still net-positive on the 2 held-out (test) groups. PBO = the fraction of splits where the "best-in-training" pick fails out-of-sample.

**Disclosed data limitation**: 2026 rows for the two loosest thresholds (0.25, 0.30) are restricted to breakdown dates already resolved for the original CLV>1/3 pull — additional qualifying 2026 dates under a looser cutoff were not included (would require a fresh MBO reload). This under-counts those two variants' own true population; it does not affect the result below, since neither was ever selected as "best-in-training" regardless.

## Result

| variant | n | mean pts |
|---|---|---|
| CLV>0.25 | 45 | +52.8 |
| CLV>0.30 | 39 | +68.0 |
| **CLV>1/3 (original)** | **36** | **+68.8** |
| CLV>0.40 | 29 | +76.3 |
| CLV>0.50 | 16 | +111.8 |

**PBO (as-if) = 0.20 (3 of 15 splits)** — well below the 0.50 no-selection-skill baseline, and comparable to `XAUUSD_ARLB1`'s own clean 0.0000, notably better than `MNQ_CAA1`'s own 0.6143 and the multi-day-HIGH-volume candidate's own 0.6500.

**The honest nuance**: "best-in-training" selection was overwhelmingly dominated by the *tightest* cutoff, not the original one — CLV>0.50 was picked 12 of 15 times, CLV>0.40 twice, and the actual original CLV>1/3 threshold only once. The reason PBO still reads low is that even when CLV>0.50 is selected in-sample, it continues to perform well out-of-sample in this check too — its own edge is not a pure in-sample fluke here. This is disclosed explicitly, not smoothed over: it echoes the same dose-response pattern already found in the parameter-robustness sweep (`reports/MBO_D2N_ROBUSTNESS_SWEEP.md`), where tighter CLV cutoffs showed larger point estimates in both real periods.

**Not adopted, explicitly**: per this project's own standing anti-cherry-picking discipline (Part I §12), this PBO exercise does *not* recommend switching D2N's own frozen parameters to CLV>0.50 — that threshold was never independently pre-registered, and selecting it now because it dominates a backward-looking search is exactly the practice this project's own methodology exists to prevent. The original CLV>1/3 threshold remains D2N's own frozen specification; this diagnostic is reported for transparency about the parameter family's own shape, not as a suggestion to re-tune.

## Classification

Diagnostic, not a hypothesis test. **D2N's own classification remains PROMISING/EXPLORATORY.** The low as-if PBO is a genuine, additional point of reassurance about D2N's own parameter family broadly — combined with the CPCV pass (`reports/MBO_D2N_CPCV_CHECK.md`), D2N has now cleared both of this project's own standard overfitting-risk diagnostics with clean results, matching or exceeding what this project's own two formally-registered candidates showed at the equivalent stage.
