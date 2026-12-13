# FX & XAU/USD Track — Cross-Pair Phase 10 — CFNAI Family (JJ/KK/MM) Leave-One-Out Jackknife Diagnostic

**Track:** FX & XAU/USD, scope: **cross-pair (GBP/USD, EUR/USD, USD/JPY)**. **Phase:** 10 (budget-free
diagnostic — NOT logged against the variant budget; USD/JPY's own budget is fully exhausted regardless).

## Motivation

GBP/USD Hypothesis JJ, EUR/USD Hypothesis KK, and USD/JPY Hypothesis MM (pooled as Cross-Pair Hypothesis NN)
all found closely-matched, mostly-significant validation-block (2022-2024) correlations between CFNAI's own
raw level and forward monthly returns — the tightest cross-pair magnitude convergence this track has produced.
A year-by-year breakdown (this track's own usual diagnostic style, used for the dollar-momentum and CPI
families) is a poor fit here: the validation block is only 35 monthly observations across 3 years (~12 per
year), too thin for a meaningful per-year correlation — and unlike the dollar-momentum family's own 2020-
concentration finding, 2020 itself is not even inside this validation block. A **leave-one-month-out (LOO)
jackknife** is used instead: recompute each pair's own validation-block correlation with each single month
excluded in turn, checking whether the pooled 35-month result is driven by a small number of extreme
observations or is genuinely distributed across the sample.

## Method

`scripts/phase10_fxgold_cfnai_jj_kk_mm_jackknife.py`. For each pair, the identical CFNAI-level-vs-forward-
return construction already used in Hypotheses JJ/KK/MM, recomputed 35 times per pair (once per excluded
month).

## Result

| Pair | n | Full r | Full p | LOO r range | LOO r std | Sign-stable across all folds? |
|---|---|---|---|---|---|---|
| GBP/USD-JJ | 35 | −0.3369 | 0.0478 | [−0.4058, −0.2690] | 0.0261 | **35/35** |
| EUR/USD-KK | 35 | −0.3548 | 0.0365 | [−0.4404, −0.2751] | 0.0287 | **35/35** |
| USD/JPY-MM | 35 | +0.3313 | 0.0519 | [+0.2744, +0.4089] | 0.0286 | **35/35** |

## Interpretation — the validation-block result is genuinely robust, not driven by a handful of outlier months

**Every single pair's own correlation stays correctly signed across all 35 leave-one-out folds, with a tight
LOO range that never approaches zero, let alone flips sign.** No single excluded month materially changes the
conclusion for any pair — the strongest and weakest LOO estimates for each pair differ by only about 0.13-0.16
in magnitude, and the standard deviation of the 35 LOO estimates is small (0.026-0.029) relative to the full-
sample effect size itself (0.33-0.35). This is a materially different, and more reassuring, robustness profile
than several of this track's other results have shown under similar scrutiny (e.g., USD/JPY Hypothesis A's own
CPCV path-stability check on its nominal 10-year-yield [DGS10] validation-block correlation, which found only
10.7% of combinatorial sub-samples both significant and correctly signed) — here, the CFNAI validation-block
effect is not fragile or concentrated in a small subset of the data, it is a genuinely stable feature of the
full 35-month window for all three pairs.

**This does not change Cross-Pair Hypothesis NN's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7/0.20)
— the development-block failure remains decisive, and this diagnostic says nothing about whether the
relationship is regime-general versus specific to 2022-2024. What it does establish is that the validation-
block finding itself, whatever its ultimate cause, is not an artifact of a few unusual months — it is a real,
stable feature of that specific 3-year window, strengthening (not weakening) the case that something genuine
was happening in FX markets' relationship to broad US economic activity during 2022-2024 specifically, even if
that relationship does not extend to the longer 2008-2021 history.

## What this does not change

Does not reopen or change GBPUSD-JJ's, EURUSD-KK's, USDJPY-MM's, or Cross-Pair Hypothesis NN's own frozen
dispositions (RESEARCH_RULES.md 0.7/0.20) — a diagnostic characterizes an already-closed result, it does not reopen it.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
