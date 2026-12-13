# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis CC Pre-Registration: Forecasting-Usable OLS Decomposition — VIX and Dollar Momentum vs. Forward GBP/USD Return

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 29 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of USD/JPY Hypothesis FF and
EUR/USD Hypothesis BB's own forecasting-usable construction (RESEARCH_RULES.md 0.11 reuse), sign matching EUR/USD-BB's
own USD-per-foreign-currency quoting convention — genuinely distinct from GBP/USD's own already-closed
Hypothesis Y, which used DTWEXBGS's own *contemporaneous forward* return (`dxy_ret`, explicitly diagnostic-
only, not known at decision time).

## 1. Candidate and mechanism family

The third and final leg of this replication (after USD/JPY-FF and EUR/USD-BB). Primary test: does the dollar's
own already-realized momentum (`dxy_mom`) itself forecast GBP/USD's forward return? Secondary, diagnostic: does
`vix_change` remain significant once `dxy_mom` is controlled for. Same mechanism family and named participant
as GBP/USD's own already-closed Hypotheses B/Y (flight-to-quality/risk-currency flows).

## 2. Construction — frozen, identical to the prior two legs except the target instrument

`vix_change[t] = VIXCLS[t] − VIXCLS[t-1]` (reused). `dxy_mom[t] = ln(DTWEXBGS[t]) − ln(DTWEXBGS[t-1])`
(reused verbatim from USD/JPY-FF and EUR/USD-BB). `gbpusd_fwd_ret[t] = ln(close_gbpusd[t+1]) −
ln(close_gbpusd[t])`.

**Statistical tool**: OLS (`statsmodels.api.OLS`), regressing `gbpusd_fwd_ret` on `[const, vix_change,
dxy_mom]` jointly — identical tool to the prior two legs.

**Predicted sign for `dxy_mom`**: **negative**, matching EUR/USD-BB's own convention (GBP/USD shares the
USD-per-foreign-currency quoting convention).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Primary: two-gate structure on `dxy_mom`'s own coefficient sign and significance (α=0.05), identical to the
prior two legs' own frozen rule. Secondary, diagnostic only, reported alongside but not gated: `vix_change`'s
own coefficient sign/significance.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_CC_dxy_momentum_forecasting"`, phase 5, trial 29 of the declared 40.

## 6. What this pre-registration explicitly does not claim

If `dxy_mom` is found SUPPORTED, this would be a genuinely forecasting-usable raw edge (0.2) — no entry
timing, execution modeling, cost analysis, or position sizing performed. No causal claim between VIX, the
dollar's own momentum, and GBP/USD's own move — correlational decomposition only.
