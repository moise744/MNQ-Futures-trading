# MNQ Phase 10 — Hypothesis WWW/XXX (1-Minute Bollinger Touch Reversion, ATR Stop): CPCV/PSR Robustness Check

**Budget-free diagnostic, not a new hypothesis test — no variant-budget cost.** Reuses Hypothesis XXX's own
already-frozen, already-closed dev-block construction exactly as specified
(`scripts/phase5_hypothesis_xxx_bollinger_atr_stop.py`), purely to check whether its near-miss dev-block result
(Gate 1 PASS mean=+0.4928pt p=0.0030, Gate 2 FAIL by 0.007pt, n=14,149) is a stable pattern across the dev
block's own sub-periods, or concentrated in a narrow slice — the same budget-free robustness-checking
convention already used for H_S (`phase10_hypothesis_s_cpcv_corrected.py`) and Monday-RTH
(`phase10_monday_rth_effect_full_validation.py`). Script: `scripts/phase10_hypothesis_xxx_cpcv.py`.

## 1. Results

**PSR** (is the dev-block Sharpe distinguishable from zero): per-trade Sharpe +0.0244, **PSR=0.9985** — very
strongly supportive at this sample size, though a small positive per-trade Sharpe at n=14,149 predictably
produces a PSR near 1 regardless of practical materiality; read alongside the CPCV/year breakdown below, not in
isolation.

**CPCV path-stability** (8 chronological groups, all C(8,2)=28 combinatorial 2-group paths):

| Metric | Value |
|---|---|
| Mean of path means | +0.4928pt (matches the full-sample single estimate exactly) |
| Std of path means | 0.3890pt |
| Min / Max path mean | −0.1163pt / +1.2371pt |
| Fraction of paths with mean > 0 | 85.7% |
| Fraction of paths individually significant (p<0.05) | **25.0%** |
| Fraction of paths meeting both significant AND material (>0.5pt) | **25.0%** |

**Year-by-year breakdown**:

| Year | n | Mean | p |
|---|---|---|---|
| 2020 | 3,529 | +0.5069pt | 0.110 |
| 2021 | 3,542 | +0.3637pt | 0.203 |
| 2022 | 3,567 | **+1.1387pt** | **0.006** |
| 2023 | 3,511 | −0.0474pt | 0.896 |

## 2. Interpretation — the signal is real on average but NOT stable; it is concentrated almost entirely in 2022

**This materially qualifies WWW/XXX's own already-marginal result.** While 85.7% of combinatorial paths land
on the correct (positive) side, only a quarter are independently significant and material — meaning most of the
dev block's own apparent edge is not, on its own, distinguishable from noise; it is being carried by a
concentrated subset. The year breakdown makes this explicit: **2022 alone** is both significant and (at
+1.14pt) comfortably material, more than double the pooled dev-block mean; 2020 is a near-miss; 2021 and 2023
show essentially nothing, with 2023 landing on a flat/slightly negative point estimate. This is the same
regime-concentration pattern already documented elsewhere in this project — H_S's own reversion effect was
found to concentrate specifically in low-realized-volatility regimes, with **2022 H1 independently confirmed as
an 89.9th-percentile-volatility outlier year** in that same analysis
(`PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md`). Here the direction is different (this signal's strength, not
weakness, concentrates in the volatile year), but the underlying lesson is consistent: **a pooled 4-year mean
can look like a stable edge while actually being a single unusual year's contribution diluted across three flat
ones** — exactly the kind of artifact CPCV and year-by-year breakdowns exist to catch.

## 3. Disposition

**This does not change XXX's own frozen disposition (NOT SUPPORTED, Gate 2 failed)** — that decision stands
exactly as reported. What this adds is a disclosed, honest robustness qualification for anyone considering
further work on this specific Bollinger/ATR-stop construction: **it is not currently a stable, regime-general
signal** — it is, at best, a real but concentrated 2022-specific pattern, plausibly volatility-regime-linked
(consistent with, though not proven identical to, H_S's own already-documented volatility sensitivity). A
future, genuinely fresh, independently pre-registered hypothesis explicitly conditioning this construction on a
realized-volatility regime filter (rather than pooling across regimes) would be a well-motivated candidate — not
tested here, and not free, since adding a regime filter is a new hypothesis variant per RESEARCH_RULES.md 0.19, not a
free re-interpretation of this diagnostic.

## 4. Variant budget

**No cost.** Budget-free Stage 2/robustness diagnostic on an already-closed hypothesis's own already-computed
dev-block signal, per the established precedent (H_S's, Monday-RTH's own CPCV/PBO diagnostics). **MNQ track:
103 of 105 used, 2 remaining — unchanged by this entry.**
