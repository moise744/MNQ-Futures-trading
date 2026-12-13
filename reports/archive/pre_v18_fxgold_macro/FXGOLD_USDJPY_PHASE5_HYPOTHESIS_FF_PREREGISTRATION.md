# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis FF Pre-Registration: Forecasting-Usable OLS Decomposition — VIX and Dollar Momentum vs. Forward USD/JPY Return

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 32 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new statistical construction relative to Hypothesis
BB (RESEARCH_RULES.md 0.19): both predictors here are known at decision time, unlike BB's own explicitly-diagnostic
same-window `dxy_ret` covariate.

## 1. Candidate and mechanism family — closing the specific limitation BB's own results explicitly disclosed

Hypothesis BB (and its cross-pair legs EUR/USD-Y, GBP/USD-Y) decomposed USD/JPY's own VIX relationship using
`dxy_ret` — DTWEXBGS's own *contemporaneous forward* return, covering the identical window as the target being
predicted. That pre-registration explicitly disclosed this as diagnostic only, "not a forecasting-usable
predictor," since `dxy_ret` is not actually known at the moment a real prediction would be made. **This
hypothesis closes that gap**: it tests whether VIX changes retain forecasting power for USD/JPY's own forward
return once the dollar's own *already-realized, prior-period* momentum — genuinely known at decision time — is
controlled for.

**Mechanism**: Hypothesis AA established that the broad dollar index responds to VIX changes; if that dollar
response has any persistence (autocorrelation) from one day to the next, then the dollar's own most recent
realized move (`dxy_mom`, known at time `t`) may itself carry forward-looking information about USD/JPY's own
next move, independent of or jointly with the current day's VIX change. This tests a genuinely different
question from AA and BB: not "does VIX explain the dollar's forward move" (AA) or "does the dollar's
contemporaneous move explain away VIX's own relationship with USD/JPY" (BB, diagnostic), but **"do VIX changes
and the dollar's own recent, already-known momentum jointly forecast USD/JPY's own next move, using only
information available in advance."**

**Named participant**: unchanged from AA/BB — flight-to-quality flows into the dollar, now examined for
short-horizon persistence.

## 2. Construction — frozen

`vix_change[t] = VIXCLS[t] − VIXCLS[t-1]` (reused from Hypotheses C/AA/BB, RESEARCH_RULES.md 0.11). `dxy_mom[t] =
ln(DTWEXBGS[t]) − ln(DTWEXBGS[t-1])` — **the dollar index's own already-realized prior-period return, fully
known at time `t`** (the critical distinction from BB's own `dxy_ret`, which used `DTWEXBGS[t+1]` — not yet
known). `usdjpy_fwd_ret[t] = ln(close_usdjpy[t+1]) − ln(close_usdjpy[t])` (reused from Hypotheses C/BB).

**Statistical tool**: OLS (`statsmodels.api.OLS`), regressing `usdjpy_fwd_ret` on `[const, vix_change,
dxy_mom]` jointly — the same tool as Hypothesis BB, applied to a genuinely forecasting-usable predictor set.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

For each block, fit the OLS model and extract the `vix_change` coefficient's own sign and p-value, exactly as
Hypothesis BB's own three-outcome framing (explicitly not a single-direction SUPPORTED/NOT-SUPPORTED template,
RESEARCH_RULES.md 0.20):

- **"Dollar-momentum explains it" outcome**: `vix_change` coefficient NOT significant (p ≥ 0.05) once
  `dxy_mom` is included — the dollar's own recent momentum, not the current-day VIX change itself, is what
  actually carries forward-looking information for USD/JPY.
- **"Residual VIX effect" outcome**: `vix_change` coefficient remains significant — VIX itself retains
  independent forecasting content beyond the dollar's own recent momentum.

**Separately and additionally**, this hypothesis's own primary interest is the significance and sign of
`dxy_mom` itself: if the dollar's own prior-day move positively and significantly predicts USD/JPY's own next
move, that would be a genuinely new, forecasting-usable raw-edge finding (a dollar-momentum effect), reported
and evaluated on its own two-gate terms (α=0.05, one-tailed positive, decisive on Gate 1 passing before Gate 2
is decisive) — this is the hypothesis's own actual SUPPORTED/NOT SUPPORTED claim, with the `vix_change`
decomposition reported as a secondary, diagnostic finding alongside it.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_FF_dxy_momentum_forecasting"`, phase 5, trial 32 of the declared 40.

## 6. What this pre-registration explicitly does not claim

If `dxy_mom` is found SUPPORTED, this would be a genuinely forecasting-usable raw edge (0.2) — still no entry
timing, execution modeling, cost analysis, or position sizing performed. No causal claim between VIX, the
dollar's own momentum, and USD/JPY's own move — correlational decomposition only.
