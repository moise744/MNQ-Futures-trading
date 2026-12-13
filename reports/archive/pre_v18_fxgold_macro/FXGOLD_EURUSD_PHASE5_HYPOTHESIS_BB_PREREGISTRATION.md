# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis BB Pre-Registration: Forecasting-Usable OLS Decomposition — VIX and Dollar Momentum vs. Forward EUR/USD Return

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 28 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of USD/JPY Hypothesis FF's own
forecasting-usable construction (RESEARCH_RULES.md 0.11 reuse), sign flipped for EUR/USD's own USD-per-EUR quoting
convention — genuinely distinct from EUR/USD's own already-closed Hypothesis Y, which used DTWEXBGS's own
*contemporaneous forward* return (`dxy_ret`, explicitly diagnostic-only, not known at decision time).

## 1. Candidate and mechanism family

USD/JPY Hypothesis FF found that VIX changes retain significant forecasting content for USD/JPY's own forward
return in the development block even after controlling for the dollar's own already-known prior-day momentum
(`dxy_mom`) — a genuine strengthening, using only forecasting-usable information, of the diagnostic finding
already established by Hypothesis BB (which used the not-yet-known `dxy_ret`). This hypothesis tests whether
the same pattern — VIX's own residual, forecasting-usable forecasting content for EUR/USD, beyond the dollar's
own recent realized momentum — replicates on EUR/USD. **Primary test**: does the dollar's own already-realized
momentum (`dxy_mom`) itself forecast EUR/USD's forward return? **Secondary, diagnostic**: does `vix_change`
remain significant once `dxy_mom` is controlled for.

**Named participant**: unchanged from EUR/USD's own Hypotheses C/Y — flight-to-quality/risk-currency flows.

## 2. Construction — frozen, identical to USD/JPY-FF except the sign convention and target instrument

`vix_change[t] = VIXCLS[t] − VIXCLS[t-1]` (reused, RESEARCH_RULES.md 0.11). `dxy_mom[t] = ln(DTWEXBGS[t]) −
ln(DTWEXBGS[t-1])` — the dollar index's own already-realized prior-period return, fully known at time `t`
(identical construction to USD/JPY-FF, reused verbatim). `eurusd_fwd_ret[t] = ln(close_eurusd[t+1]) −
ln(close_eurusd[t])`.

**Statistical tool**: OLS (`statsmodels.api.OLS`), regressing `eurusd_fwd_ret` on `[const, vix_change,
dxy_mom]` jointly — identical tool to USD/JPY-FF.

**Predicted sign for `dxy_mom`**: **negative** — EUR/USD's own USD-per-EUR quoting convention means dollar
strength (positive `dxy_mom`) should, if the momentum-persistence mechanism holds, predict a EUR/USD decline
(negative forward return), the mirror-opposite of USD/JPY's own predicted positive sign.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Primary: two-gate structure on `dxy_mom`'s own coefficient sign and significance (α=0.05), identical to
USD/JPY-FF's own frozen rule. Secondary, diagnostic only, reported alongside but not gated: `vix_change`'s own
coefficient sign/significance, using the same "dollar-momentum-explains-it" vs. "residual VIX effect" framing
already used in BB/FF.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_BB_dxy_momentum_forecasting"`, phase 5, trial 28 of the declared 40.

## 6. What this pre-registration explicitly does not claim

If `dxy_mom` is found SUPPORTED, this would be a genuinely forecasting-usable raw edge (0.2) — no entry
timing, execution modeling, cost analysis, or position sizing performed. No causal claim between VIX, the
dollar's own momentum, and EUR/USD's own move — correlational decomposition only.
