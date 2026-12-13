# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis CC Results: Forecasting-Usable OLS Decomposition — VIX and Dollar Momentum vs. Forward GBP/USD Return

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_CC_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED per the frozen two-gate rule — but Gate 1 genuinely PASSES**, the strongest development-block result in this three-pair family, before validation reverses sign significantly, completing a genuinely three-way-different cross-pair picture

## Gate 1 — Development block (2008-2021)

n=3,273. OLS: `gbpusd_fwd_ret ~ const + vix_change + dxy_mom`.

- `dxy_mom` (primary test) coefficient: **−0.058544, p=0.0373** — **significant AND correctly signed**
  (predicted negative) — the only one of the three pairs' own development-block `dxy_mom` results to
  independently clear α=0.05.
- `vix_change` coefficient: −0.000030, p=0.5342 — **not significant** — **"DOLLAR-MOMENTUM EXPLAINS IT"** —
  the opposite pattern from both USD/JPY-FF's and EUR/USD-BB's own development blocks, where `vix_change`
  stayed significant (RESIDUAL VIX EFFECT).
- Cross-check (univariate `dxy_mom` vs. `gbpusd_fwd_ret`): r=−0.0403, p=0.0213 — significant and correctly
  signed on its own too, corroborating the multivariate result.
- R²=0.0017.

**Gate 1 PASSES.**

## Gate 2 — Validation block (2022-2024)

n=704.

- `dxy_mom` coefficient: **+0.140720, p=0.0249** — **significant AND wrong-signed** — closely matching
  EUR/USD-BB's own validation-block reversal in both direction and similar magnitude (EUR/USD-BB:
  +0.138224, p=0.0098; GBP/USD-CC: +0.140720, p=0.0249).
- `vix_change` coefficient: **−0.000311, p=0.0187** — significant — **"RESIDUAL VIX EFFECT"** — the opposite
  of GBP/USD-CC's own development-block outcome, and the opposite of EUR/USD-BB's own validation-block outcome
  (which was a near-miss "explained" result, p=0.0507).
- Cross-check (univariate `dxy_mom` vs. `gbpusd_fwd_ret`): r=+0.0653, p=0.0834 — correctly directioned toward
  the reversal but only a near-miss on its own, weaker than the multivariate result.
- R²=0.0121.

**Gate 2 FAILS** (wrong-signed, despite significance). Per the frozen two-gate rule, a later gate's own
significance never rescues an earlier gate's own failure in the *other* direction — but here it is Gate 1 that
passes and Gate 2 that actively reverses; both gates must independently pass in the *same* predicted direction,
so the overall result is **NOT SUPPORTED**.

## Interpretation — completing a genuinely three-way-different cross-pair picture

**No two of the three pairs share the same shape for `dxy_mom` itself**: USD/JPY-FF, a weak, uninformative
null throughout (correctly signed-but-ns in dev, wrong-signed-but-ns in validation); EUR/USD-BB, weak-but-
correctly-signed in dev, then a significant wrong-signed reversal in validation; GBP/USD-CC, **significant and
correctly signed in dev**, then an equally significant wrong-signed reversal in validation, closely matching
EUR/USD-BB's own validation-block magnitude and direction. **The validation-block reversal itself, however, is
now shared by two of three pairs (EUR/USD, GBP/USD — the two sharing the USD-per-foreign-currency quoting
convention) with strikingly similar coefficients (+0.138 vs. +0.140) and both independently significant
(p=0.0098, p=0.0249)** — a genuinely notable cross-pair convergence in the *opposite* direction from what
either hypothesis originally predicted, distinct from and stronger than USD/JPY's own weak, non-significant
validation-block lean (+... actually wrong-signed but ns).

**The secondary `vix_change` diagnostic also shows a clean three-way pattern, itself informative**: USD/JPY-FF
and EUR/USD-BB both show `vix_change` significant in development and fading toward (EUR/USD) or reaching
(USD/JPY) non-significance in validation; GBP/USD-CC shows the **exact mirror** — `vix_change` NOT significant
in development, then SIGNIFICANT in validation. No single, simple story (e.g., "VIX's own residual content
generally fades in 2022-2024") describes all three pairs uniformly.

**Not chased into a further hypothesis this round** (RESEARCH_RULES.md 0.7). The genuinely interesting, disclosed-but-
not-adopted observation from this three-pair family as a whole: a validation-block-specific, cross-pair
(EUR/USD and GBP/USD, not USD/JPY) reversal of the dollar-momentum-persistence relationship, with USD/JPY once
again the pair that does *not* share the pattern the other two show together — consistent with, though not
identical to, this track's own repeatedly-documented finding that USD/JPY frequently behaves as the outlier
pair in 2022-2024-window comparisons, except here it is USD/JPY that is the *quiet* one and EUR/USD+GBP/USD
that share the active, significant effect. A genuinely fresh, independently pre-registered hypothesis testing
this specific EUR/USD+GBP/USD 2022-2024 reversal directly (not as a byproduct of a decomposition originally
designed to test the opposite direction) is named as a legitimate future candidate, not adopted here.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=29`. **GBP/USD variant budget: 29 of 40 used,
11 remaining.**
