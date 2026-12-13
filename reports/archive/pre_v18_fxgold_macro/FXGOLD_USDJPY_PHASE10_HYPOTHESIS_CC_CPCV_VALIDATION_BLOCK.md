# FX & XAU/USD Track — USD/JPY Phase 10 — Hypothesis CC CPCV Path-Stability Diagnostic

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 10 (budget-free diagnostic — NOT logged against the
variant budget; USD/JPY's own budget is fully exhausted regardless).

## Motivation

The existing Hypotheses A/D CPCV diagnostic (`FXGOLD_USDJPY_PHASE10_HYPOTHESIS_AD_CPCV_VALIDATION_BLOCK.md`)
checked whether USD/JPY's own DGS10 (nominal yield, Hypothesis A) and WTI oil (Hypothesis D) validation-block
near-misses were genuinely stable across combinatorial sub-periods, finding a sharp contrast (A: only 10.7%
of paths both significant and correctly signed; D: 39.3%). **Hypothesis CC (DFII10, the 10-year real yield —
arguably the more theoretically important of the two yield predictors, and the one that anchors the pooled
Cross-Pair Hypothesis DD) has never itself received this specific check.** This diagnostic completes that
comparison, reusing the identical methodology for direct comparability.

## Method

`scripts/phase10_fxgold_usdjpy_cc_cpcv_validation_block.py`. Identical to the existing A/D diagnostic: 8
groups, C(8,2)=28 combinatorial 2-group paths, `block_bootstrap_correlation`, on USD/JPY's own DFII10
validation-block (2022-2024) panel.

## Result

| Predictor | Pooled r | Pooled p | Same-signed paths | Sig + correct-signed paths |
|---|---|---|---|---|
| Hypothesis A (DGS10 nominal) | +0.0922 | 0.0280 | 85.7% | **10.7%** (already reported) |
| Hypothesis D (WTI oil) | (not restated here) | — | — | **39.3%** (already reported) |
| **Hypothesis CC (DFII10 real)** | **+0.0602** | **0.1460** | **78.6%** | **0.0%** |

Note: the pooled r/p reported here (n=715, r=+0.0602, p=0.1460) is computed via `block_bootstrap_correlation`
directly on this diagnostic's own panel construction, essentially identical to (and consistent with) the
original Hypothesis CC results report's own reported figure (r=+0.0602, p=0.1472) — the tiny p-value
difference reflects bootstrap-seed/implementation-detail noise, not a substantive discrepancy.

## Interpretation — DFII10's own validation-block near-miss is even less robust than DGS10's own already-fragile one

**Zero of the 28 combinatorial sub-samples were both significant and correctly signed for Hypothesis CC** — a
weaker robustness profile than even Hypothesis A's own already-disclosed fragility (10.7%). This is not
surprising given the starting point: Hypothesis CC's own full-sample validation correlation (p=0.1460) never
cleared significance to begin with, unlike Hypothesis A's own full-sample correlation (p=0.0280, which did
clear significance on the complete pooled sample even though most sub-samples did not). A predictor whose full
pooled sample is itself only a near-miss will almost mechanically show zero combinatorial paths clearing
significance, since every sub-sample has a smaller effective n than the full 715-observation pool.

**The 78.6% same-sign rate (lower than Hypothesis A's own 85.7%) is the more informative single number here**:
it says the *direction* of DFII10's own relationship is somewhat less consistently reproduced across sub-
samples than DGS10's own direction was, even though DFII10's own point estimate is smaller in magnitude.
Combined, this diagnostic adds a further, specific reason (beyond the already-known 2022-2024 regime-anomaly
explanation applying to the whole yield family) that Hypothesis CC's own validation-block near-miss should be
read with real caution: it is both weaker in raw magnitude and less directionally stable across sub-periods
than the already-fragile DGS10 result it sits alongside.

## What this does not change

Does not reopen or change Hypothesis CC's own frozen NOT SUPPORTED disposition, nor Cross-Pair Hypothesis DD's
own frozen disposition (RESEARCH_RULES.md 0.7/0.20) — a diagnostic characterizes an already-closed result, it does not
reopen it.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
