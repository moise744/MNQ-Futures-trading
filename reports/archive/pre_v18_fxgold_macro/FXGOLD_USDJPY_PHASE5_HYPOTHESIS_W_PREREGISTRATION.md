# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis W Pre-Registration: US 10Y-2Y Treasury Yield Curve Slope

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 23 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new construction, distinct from Hypotheses A and B

Hypothesis A tested the 10-year Treasury yield's own level change; Hypothesis B tested the 2-year Treasury
yield's own level change — both as standalone predictors, each already fully closed across all three pairs
(no clean support anywhere; both showed the recurring dev-fail/validation-pass pattern on USD/JPY, clean nulls
elsewhere). **This hypothesis tests a structurally different variable: the yield curve slope itself**
(`DGS10 − DGS2`), a genuinely distinct predictor from either level in isolation — the slope captures the
*relative* pricing of long-duration versus near-term rate expectations, information neither series alone
contains (two curves with identical 10-year levels but very different 2-year levels imply very different
market expectations about the near-term Fed path, and vice versa). Not previously tested in this track under
any construction — a fresh mechanism family per RESEARCH_RULES.md 0.19.

**Mechanism**: a widening (steepening) yield curve — the 10-year yield rising relative to the 2-year — is
proposed to reflect either reduced near-term expectations of Fed easing, persistent inflation/term-premium
concerns, or improving longer-run growth expectations, all of which are dollar-supportive relative to a
flattening or inverting curve (which typically reflects anticipated near-term easing and/or recession
concerns). This is the standard, widely-cited "term premium/growth expectations" reading of curve slope as a
macro signal — disclosed honestly, per this track's own standing practice, as a debatable interpretation
rather than a settled mechanism: yield curve slope is also used in the opposite direction by some market
participants (a bear-steepening driven by inflation-risk repricing can coincide with dollar weakness in
some regimes) — this ambiguity is a known, disclosed property of the predictor, not resolved here, only
tested against the data on its own terms.

**Named participant**: not a single specific counterparty — a broad, diffuse repricing of relative rate
expectations across the yield curve, the same disclosed-limitation standard already applied to this track's
own other yield-differential hypotheses (A, B).

**Sign, stated in advance**: **positive** — a widening 10yr-2yr spread on day `t` predicts USD/JPY
appreciation (dollar strength) on day `t+1`, mirroring Hypothesis A's own sign convention (curve steepening
read as dollar-supportive via the term-premium channel).

## 2. Construction — frozen

`slope[t] = DGS10[t] − DGS2[t]`. `slope_change[t] = slope[t] − slope[t-1]`. `fwd_return[t+1] =
ln(USDJPY_close[t+1]) − ln(USDJPY_close[t])`, identical target construction to every prior hypothesis in this
track. Same one-day lag, same no-lookahead reasoning as Hypotheses A/B (both DGS10 and DGS2 are known facts
before the following FX trading day's own close). **Statistical tool**: `block_bootstrap_correlation`, three
horizons (1d primary, 5d/10d secondary, reported for transparency, never acted on within this same round).

## 3. Sample period and split — identical to every prior USD/JPY hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout:
2025-present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block, primary 1d horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**. Gate 2
(validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate
1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_W_yield_curve_slope"`, phase 5, trial 23 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No
resolution is offered for the disclosed sign ambiguity in yield-curve-slope interpretation (§1) — this
hypothesis tests the stated, standard "steepening is dollar-supportive" reading against the data, on its own
terms, and reports the result honestly whichever direction it points.
