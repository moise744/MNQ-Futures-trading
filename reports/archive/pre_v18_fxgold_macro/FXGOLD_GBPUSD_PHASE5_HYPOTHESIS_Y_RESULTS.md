# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis Y Results: OLS Decomposition — Does Broad Dollar Strength Fully Explain GBP/USD's Own VIX Relationship?

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_Y_PREREGISTRATION.md`.

## Result: RESIDUAL OPPOSITE-DIRECTION EFFECT on development, FULLY EXPLAINED on validation — but the point estimate itself barely moves between blocks, a power limitation more than a sign reversal

## Gate 1 — Development block (2008-2021)

n=3,173. OLS: `gbpusd_fwd_ret ~ const + vix_change + dxy_ret`.

- `vix_change` coefficient: **+0.000154, p=0.0003** — significant, and **positive**.
- `dxy_ret` coefficient: −0.751181, p=0.0000.
- R²=0.2238.

**Outcome: RESIDUAL OPPOSITE-DIRECTION EFFECT.** Matching EUR/USD-Y's own development-block finding closely in
both sign and (roughly) magnitude — GBP/USD, net of the dollar's own broad move, shows a real, positive
residual sensitivity to VIX, the opposite of GBP/USD-B's own originally-hypothesized "GBP is an independent
risk currency" story.

## Gate 2 — Validation block (2022-2024)

n=697.

- `vix_change` coefficient: **+0.000153, p=0.1408** — **not significant**, but note the coefficient itself is
  nearly identical to the development block's own (+0.000154 → +0.000153, a difference of just 0.000001) — this
  is not a sign reversal or a materially different point estimate, only a loss of statistical power on a
  smaller validation sample.
- `dxy_ret` coefficient: −1.060808, p=0.0000.
- R²=0.3990.

**Outcome: FULLY EXPLAINED, on the frozen significance threshold — but the near-identical point estimate
argues this reflects reduced power, not a genuinely vanishing effect.**

## Interpretation

**The most power-limited-rather-than-unstable result of this 3-pair decomposition round.** Unlike USD/JPY-BB's
own result (where the coefficient itself changed sign between blocks, −0.000148 vs. +0.000186 — a genuine
directional reversal), GBP/USD's own point estimate is essentially unchanged between development and
validation (+0.000154 vs. +0.000153) — only the p-value crosses the 0.05 threshold, consistent with the smaller
validation sample simply being less powered to detect an effect of this magnitude, not with the underlying
relationship actually disappearing or reversing.

**Cross-pair synthesis, disclosed but not chased further this round (RESEARCH_RULES.md 0.7)**: this completes the
3-pair application of Hypothesis BB's own decomposition tool. EUR/USD (Hypothesis Y) shows a significant
positive residual in both blocks; GBP/USD (this hypothesis) shows a significant positive residual on
development with a validation-block point estimate essentially identical in magnitude, just underpowered;
USD/JPY (Hypothesis BB) alone shows a genuine sign reversal between blocks. **Two of three pairs are broadly
consistent with each other (a real, stable, same-direction residual effect); USD/JPY is the pair-specific
outlier**, consistent with this track's now well-established finding that USD/JPY behaves anomalously during
the confirmed-outlier 2022-2024 window in ways EUR/USD and GBP/USD do not.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=25`. **GBP/USD variant budget: 25 of 40 used, 15
remaining.**
