# FX & XAU/USD Track — EUR/USD + GBP/USD Phase 10 — Hypothesis AA CPCV Path-Stability Diagnostic

**Track:** FX & XAU/USD, pairs: **EUR/USD and GBP/USD**. **Phase:** 10 (budget-free diagnostic — NOT logged
against the variant budget).

## Motivation

USD/JPY Hypothesis CC's own CPCV check (`FXGOLD_USDJPY_PHASE10_HYPOTHESIS_CC_CPCV_VALIDATION_BLOCK.md`) found
the DFII10 (real yield) validation-block near-miss on that pair to be genuinely fragile — 0.0% of combinatorial
sub-samples both significant and correctly signed. This diagnostic completes the 3-pair robustness picture for
the real-yield family by running the identical check on EUR/USD Hypothesis AA and GBP/USD Hypothesis AA,
reusing the exact same methodology for direct comparability.

## Method

`scripts/phase10_fxgold_eurusd_gbpusd_aa_cpcv_validation_block.py`. Identical to the USD/JPY-CC diagnostic: 8
groups, C(8,2)=28 combinatorial 2-group paths, `block_bootstrap_correlation`, on each pair's own DFII10
validation-block (2022-2024) panel.

## Result

| Pair | Pooled r | Pooled p | Same-signed paths | Sig + correct-signed paths |
|---|---|---|---|---|
| USD/JPY-CC (already reported) | +0.0602 | 0.1460 | 78.6% | 0.0% |
| **EUR/USD-AA** | **−0.0785** | **0.1140** | **67.9%** | **3.6%** (1/28) |
| **GBP/USD-AA** | **−0.0895** | **0.1260** | **53.6%** | **3.6%** (1/28) |

## Interpretation — the real-yield family's own validation-block fragility is a shared property across all three pairs

**All three pairs show the DFII10 family's own validation-block near-miss to be genuinely fragile** — at most
3.6% of combinatorial sub-samples clear both significance and correct sign for any pair, a world away from the
CFNAI and RSAFS families' own materially more robust results (both showed every leave-one-out fold correctly
signed for all three pairs in this track's own earlier jackknife diagnostics). **GBP/USD's own same-sign rate
(53.6%) is particularly notable** — barely above the 50% a coin flip would produce, meaning GBP/USD's own
pooled r=−0.0895 correlation is not even reliably directionally reproduced across sub-samples, the weakest
directional consistency found for this predictor on any pair.

**This is a genuinely different robustness profile from the CFNAI/RSAFS pattern already documented this
session, and worth stating plainly**: not every dev-fail/validation-near-miss pattern in this track carries
the same internal stability. CFNAI and RSAFS's own validation-block signals, though ultimately still NOT
SUPPORTED overall (their own development blocks fail), are internally stable, recurring features of the
2022-2024 window. DFII10's own validation-block near-miss, by contrast, is both weaker in raw magnitude
(no pair individually clears α=0.05) and internally unstable across sub-samples on all three pairs — a
meaningfully less compelling case that anything genuine is being captured, even within the 2022-2024 window
alone, let alone as a stable regime-general relationship.

## What this does not change

Does not reopen or change EUR/USD-AA's, GBP/USD-AA's, or Cross-Pair Hypothesis DD's own frozen dispositions
(RESEARCH_RULES.md 0.7/0.20) — a diagnostic characterizes an already-closed result, it does not reopen it. Completes,
alongside the already-run USD/JPY-CC check, a full 3-pair robustness picture for the real-yield family.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
