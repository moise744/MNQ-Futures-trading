# MNQ Track — DSR Benchmark Second Correction: H_BB Also Logged a Non-P&L Ratio, Corrupting the Already-Once-Corrected Benchmark

**A second instance of the same category error, found while running the mandatory DSR check on Hypothesis
JJJ.** The MNQ track's own DSR benchmark was already corrected once this project cycle (5 trials — H_V, H_W,
H_Z, H_AA, plus a fifth already-excluded duplicate — mismeasuring a volatility ratio/difference as trading
P&L, reported as fixed with "corrected project-wide DSR = 0.6975" in `PHASE5_AGGREGATE_DSR_ANALYSIS_H_S_
CORRECTED.md`). That correction **missed a sixth instance**: `H_BB_closing_vol_premium_0dte_growth` logged
`ratio_2023.tolist()` — a **volatility ratio** (`closing_premium_ratio = close_vol / midday_vol`,
`scripts/phase5_hypothesis_bb_closing_vol_premium.py` line 55/100) — as its `return_series`, producing a
nonsensical Sharpe ratio of **+2.4844**, by far the largest-magnitude entry in the entire MNQ trial ledger
(next highest was 0.38).

## 1. Impact on the benchmark

| | n trials | sigma-driven sr0 (expected max Sharpe under null) |
|---|---|---|
| Original (uncorrected, both bugs present) | 91 | (never directly reported — computed inline per-script) |
| **Once-corrected (4 vol-diff trials excluded, H_BB still present)** | 87 | **0.71379** |
| **Doubly-corrected (H_BB also excluded)** | 86 | **0.30713** |

Removing H_BB alone drops the benchmark by more than half (0.714 → 0.307) — confirming it was the single
largest driver of the inflated benchmark, even more than the original 4-trial fix.

## 2. Impact on Hypothesis JJJ (dollar index effect, the trial that surfaced this)

| | Sharpe | DSR |
|---|---|---|
| Against the once-corrected benchmark (0.714) | +0.16158 | 0.000000 |
| **Against the doubly-corrected benchmark (0.307)** | +0.16158 | **0.009070** |

**JJJ's own DSR remains a decisive fail even after this correction** — unlike XAU/USD's H47, where an
analogous benchmark fix flipped the result from failing to strong, here the benchmark, while much lower than
before, is still comfortably above JJJ's own realized Sharpe. This is disclosed honestly: the correction is
real and material to the benchmark itself, but does not rescue JJJ's own DSR standing.

## 3. Impact on the project-wide "best trial" DSR figure

The `PHASE5_AGGREGATE_DSR_ANALYSIS_H_S_CORRECTED.md` report's own headline figure (project-wide DSR = 0.6975,
computed against the once-corrected 87-trial benchmark) is **itself now superseded**. Recomputed against the
doubly-corrected 86-trial benchmark (sr0=0.307): the new best-observed trial is **`H_GG_megacap_earnings_
index_continuation`** (Sharpe +0.38364, n=21, **DSR=0.621077**) — a different trial than whatever was
previously cited as best, and a lower headline DSR figure (0.621 vs. 0.6975). This is a real, disclosed
downward correction to a figure already cited elsewhere in this project's own documentation — flagged here so
it is not silently left stale.

## 4. Why this bug recurred despite the earlier fix

The original correction (5-trial exclusion) was applied ad hoc, per-script, at the time each affected DSR
check was run — no shared, reusable exclusion list or automated check was built to catch future instances.
H_BB's own logging predates that correction and was never re-audited against the same standard once the
pattern was known. **Recommendation for future sessions**: any new hypothesis whose `return_series` is not a
directly investable signed P&L series (a ratio, a volatility measure, a difference-in-differences statistic)
should use a `return_series_horizon` value ending in a clearly non-P&L-suggestive suffix (the existing
`_vol_diff` convention already does this informally) and, ideally, a shared constant list of excluded
horizons should be maintained in `engine/variant_budget.py` itself rather than re-derived per script — not
implemented here, since expanding the shared module is out of scope for a diagnostic correction, but named as
a concrete improvement for a future session.

## 5. Variant budget

Diagnostic/correction work, not logged against the variant budget — matches the precedent set for the
original 5-trial MNQ correction and for the analogous XAU/USD H12/H30/H36 correction.
