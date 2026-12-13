# MNQ Phase 10 — Hypothesis HHHH (MBO Large-Trade Continuation): CPCV/PSR/Outlier-Sensitivity Robustness Check

**Budget-free diagnostic, not a new hypothesis test — no variant-budget cost.** Reuses Hypothesis HHHH's own
already-frozen, already-closed construction exactly as specified, to check whether its near-miss dev-block
result (mean=+0.9463pt, p=0.1680, n=456) reflects a broadly distributed pattern or is concentrated in a
handful of outlier trades — directly motivated by Hypothesis IIII's own finding that widening the stop
collapsed the same underlying signal's edge to essentially zero, matching the precedent already established
for XXX and YYY. Script: `scripts/phase10_hypothesis_hhhh_cpcv.py`.

## 1. Results

**PSR**: per-trade Sharpe +0.0641, **PSR=0.9586** — nominally strong in isolation, though (as already
established for EEEE/XXX in this project) a small positive Sharpe at this sample size predictably produces a
high PSR regardless of practical robustness; read alongside the CPCV and outlier checks below, not alone.

**CPCV path-stability** (8 chronological groups, all C(8,2)=28 combinatorial 2-group paths):

| Metric | HHHH (this check) | For comparison: XXX | For comparison: YYY |
|---|---|---|---|
| Fraction of paths with mean > 0 | **67.9%** | 85.7% | 89.3% |
| Fraction of paths individually significant+material | **7.1%** | 25.0% | 14.3% |
| Std of path means | **1.4886pt** (vs. mean 0.9463pt — std exceeds the mean) | 0.3890pt | 0.2047pt |

**HHHH's own CPCV profile is materially less stable than either prior diagnostic in this family** — a lower
fraction of positive-signed paths, a much lower fraction of individually significant-and-material paths, and a
standard deviation across paths that actually *exceeds* the point estimate itself (1.49pt std vs. 0.95pt mean).

**Outlier sensitivity** (dropping the largest-magnitude trade(s) from the full n=456 sample):

| | n | Mean |
|---|---|---|
| Full sample | 456 | +0.9463pt |
| Drop largest 1 trade | 455 | **+0.4956pt** (roughly halved) |
| Drop largest 3 trades | 453 | **+0.1534pt** (collapses toward zero) |

## 2. Interpretation — HHHH's near-miss is substantially outlier-driven, not a broad, stable pattern

**This directly explains Hypothesis IIII's own otherwise-puzzling result.** Dropping just the single largest
trade from HHHH's 456-trade sample cuts the mean roughly in half; dropping the top three collapses it to near
nothing. A result this sensitive to a handful of individual observations is, by construction, exactly the kind
of signal a *different* stop construction (IIII's own 1.5×ATR stop, materially wider than HHHH's tight
bar-extreme stop) would be expected to disrupt — a different stop changes which specific large-magnitude trades
get cut short versus allowed to run, and if the aggregate result already depends heavily on a small number of
those trades, a stop-construction change can easily flip the outcome from a promising near-miss to
approximately zero, exactly what IIII found.

**Net assessment**: HHHH's own dev-block near-miss should not be read as a broadly-distributed, robust edge
that merely fell short on power — the CPCV and outlier-sensitivity evidence together indicate it is
substantially concentrated in a small number of individual large trades, a materially weaker evidentiary
position than either the WWW/XXX-family near-miss (2022-concentrated, but stable within that year, per
`PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md`) or YYY's own decisive, broadly-distributed reversal
(`PHASE10_HYPOTHESIS_YYY_CPCV_ROBUSTNESS.md`).

## 3. Disposition

Does not change HHHH's own frozen disposition (NOT SUPPORTED) or IIII's own (NOT SUPPORTED) — both stand
exactly as reported. This diagnostic downgrades HHHH from "a promising near-miss worth flagging for a future
session" to "a fragile, outlier-driven result that does not currently warrant further pursuit absent a
genuinely different construction" — an honest, disclosed correction to the framing offered when HHHH was first
reported, made explicit here rather than left implicit.

## 4. Variant budget

**No cost.** Budget-free Stage 2/robustness diagnostic on an already-closed hypothesis's own already-computed
dev-block signal, matching the precedent already established for XXX, YYY, H_S, and Monday-RTH. **MNQ track:
112 of 115 used, 3 remaining — unchanged by this entry.**
