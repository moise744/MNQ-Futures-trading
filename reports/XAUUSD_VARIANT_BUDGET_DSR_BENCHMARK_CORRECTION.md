# XAU/USD Track — DSR Benchmark Correction: 3 Trials Logged a Volatility-Difference Metric as Their Return Series, Inflating Every DSR Computed Against the Full Ledger

**A real bug, found via the owner-directed "push the DSR tension further" investigation on the
breakeven-inflation candidate. Same category error already found and corrected once on the MNQ track this
session (5 trials mismeasuring a volatility ratio/difference as trading P&L) — an independent instance on the
XAU/USD track, not previously caught.**

## 1. The bug

`engine/features/deflated_sharpe.py`'s `expected_max_sharpe_under_null()` computes the DSR benchmark from the
**standard deviation of every logged trial's own realized Sharpe ratio** across the whole ledger — a
methodology that assumes every logged `return_series` represents a comparable, signed trading-P&L series.
Three trials violate this: **H12, H30, H36** (all "pre/post scheduled-event volatility regime"
difference-in-differences tests — FOMC, NFP, and COT-release respectively) logged
`return_series=diff_fomc.tolist()` / equivalent — a **volatility-difference metric** (post-window realized
vol minus pre-window realized vol), explicitly self-labeled with `return_series_horizon` values
`fomc_pre_post_vol_diff` / `nfp_pre_post_vol_diff` / `cot_pre_post_vol_diff`, never intended as a trading
return series. These hypotheses' own SUPPORTED-DESCRIPTIVE-ONLY dispositions were always correct and are
**unaffected** — the bug is specifically that `sharpe_ratio()`, when later run indiscriminately over the full
trial ledger to build the DSR benchmark population, treated these three non-P&L series as if they were
ordinary trading Sharpes. Because a volatility-regime shift is small, one-directional, and low-variance
relative to its own mean, this produces nonsensical "Sharpe ratios" of **+1.7501 (H30)**, **+1.5490 (H12)**,
and **-0.2226 (H36)** — the two largest-magnitude entries in the entire 48-trial ledger by a wide margin.

## 2. Impact

`expected_max_sharpe_under_null()` uses these three inflated/distorted values to estimate `sigma_sr` (the
dispersion of Sharpe ratios across trials), which directly sets the DSR benchmark:

| | n trials | sigma_sr | sr0 (expected max Sharpe under null) |
|---|---|---|---|
| **Original (biased)** | 48 | 0.3362 | **0.75994** |
| **Corrected (excl. H12/H30/H36)** | 45 | 0.0687 | **0.15364** |

The corrected benchmark is **~5x lower**. Every DSR computed against the biased 0.76 benchmark this session
(H43 through H47, and by extension every prior XAU/USD DSR check that used `load_all_trials()`'s full
population) was being held to an artificially inflated bar.

## 3. Corrected DSR for the breakeven-inflation candidate (H43–H47)

| Trial | Sharpe | DSR (original, biased sr0=0.760) | **DSR (corrected, sr0=0.154)** |
|---|---|---|---|
| H43 (pooled) | +0.0436 | 0.0000 | 0.0000 |
| H44 (median split) | +0.0819 | ~0.0000 | 0.0032 |
| H45 (top-quartile, dev, adaptive) | +0.1457 | ~5.3e-69 | **0.4131** |
| H46 (median, validation, non-adaptive) | +0.0897 | 0.0000 | **0.0602** |
| **H47 (top-quartile, validation, non-adaptive)** | **+0.1886** | 0.0000 | **0.7448** |

**H47's corrected DSR (0.7448) is a materially different picture from the originally-reported 0.000000** —
DSR is itself interpretable as a probability the true (deflated) Sharpe exceeds the trial-count-corrected
benchmark; 0.74 is a meaningfully strong, though not decisively conclusive (commonly-cited strict comfort
levels run ~0.95), result. H46 also improves substantially (0.060, up from 0.0000) though remains short of
even a loose 0.5 bar. H45 also improves dramatically (0.413) — informative context, though H45's own adaptive
construction (H44→H45 escalation) remains an independent, unrelated reason to trust it less than H46/H47,
unaffected by this correction.

## 4. Checked against the other already-closed XAU/USD Category B candidates

Applying the same corrected benchmark to every other named Category B finding on this track:

| Trial | Sharpe | DSR (corrected) |
|---|---|---|
| H2 (Asian/London session) | -0.0346 | 0.0000 |
| H27 (PM Fix pre-drift) | +0.0644 | 0.0000 |
| H28 (AM Fix pre-drift) | +0.0532 | 0.0000 |
| H32 (silver/gold lead-lag) | +0.0006 | 0.0000 |
| H37 (weekly gap reversion) | +0.1192 | 0.2791 |

**H2, H27, H28, H32 remain decisively DSR-failed even under the much more permissive corrected benchmark** —
their own raw per-bet Sharpe ratios are simply too low to clear any reasonable bar, correction or not; their
disposition is unchanged. **H37 improves (0.0000 → 0.2791)**, still below a loose 0.5 threshold but a real,
disclosed change worth noting alongside the breakeven candidate's own correction.

## 5. What this does and does not mean

**Does not** retroactively validate any candidate's underlying statistical result — the correlation,
p-value, cost-clearance, CPCV, and PBO checks already run for H43–H47 are entirely unaffected (none of them
used this benchmark). **Does** mean every DSR figure reported this session and in prior XAU/USD work that drew
on the full 48-trial ledger was computed against an inflated, incorrect benchmark, and should be read with
this correction going forward. **H47 is now, by a meaningful margin, the XAU/USD track's strongest candidate
by every one of RESEARCH_RULES.md 0.5's required tools** — correlation (p=0.0000), cost-clearance (2.19x), CPCV
(89.3% stable), PBO (5.71%, low overfitting probability), and now DSR (0.745, corrected) — though still not
unilaterally declared Category C given DSR's own conventional stricter comfort level (~0.95) and given H47's
own construction traces back through H45's adaptive-threshold history (mitigated, not eliminated, by H47's own
independent non-adaptive OOS re-test).

## 6. Fix going forward

`engine/xauusd_variant_budget.py`'s trial-loading convention should exclude non-P&L `return_series_horizon`
values (`fomc_pre_post_vol_diff`, `nfp_pre_post_vol_diff`, `cot_pre_post_vol_diff`) from any future DSR
benchmark computation — noted here as a standing correction for all future DSR checks on this track, not
applied as a code change to the trial log itself (append-only, per this project's own established convention
for the analogous MNQ-track bug).

## 7. Variant budget

Diagnostic/correction work — not logged against the variant budget, matching the precedent already set for
the MNQ-track DSR correction earlier this session.
