# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis Y Pre-Registration: OLS Decomposition — Does Broad Dollar Strength Fully Explain EUR/USD's Own VIX Relationship?

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 25 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). Reuses USD/JPY Hypothesis BB's own genuinely new statistical
tool (multiple OLS regression) — a cross-pair replication of BB's own construction, not a new tool.

## 1. Candidate and mechanism family — directly resolving a question EUR/USD's own Hypothesis C explicitly left open

EUR/USD Hypothesis C (VIX vs. EUR/USD forward return) explicitly disclosed, in advance, that it "could not
disambiguate 'EUR is a risk currency' from 'USD is a dominant safe haven,' since both predict the same sign
for this pair" — and its own results named "a proper multi-currency regression design, capable of actually
disambiguating the two stories," as a future candidate, not attempted at the time. USD/JPY Hypothesis AA has
since directly established that the broad dollar index (DTWEXBGS) does strengthen on VIX rises (SUPPORTED,
robust, stable), and Hypothesis BB introduced the exact regression tool needed. **This hypothesis applies that
tool to EUR/USD directly, closing the gap EUR/USD-C's own results explicitly flagged.**

**Mechanism**: if EUR/USD's own (mixed, non-decisive) VIX relationship is entirely a byproduct of the dollar's
own broad strengthening (EUR/USD mechanically falls simply because EUR is one of DTWEXBGS's own largest
components, weighted heavily against a generally strengthening dollar), then once `dxy_ret` is controlled for,
EUR/USD's own residual VIX sensitivity should not be significant. If, instead, EUR carries its own genuine
"risk currency" character (sold specifically when global risk aversion rises, independent of the dollar's own
broad move), a significant negative residual coefficient should remain.

**Named participant**: not newly identified — decomposes flows already invoked by Hypotheses C and AA.

## 2. Construction — frozen, identical statistical tool to Hypothesis BB, applied to EUR/USD

`vix_change[t] = VIXCLS[t] − VIXCLS[t-1]`. `dxy_ret[t] = ln(DTWEXBGS[t+1]) − ln(DTWEXBGS[t])`. `eurusd_fwd_ret[t]
= ln(close_eurusd[t+1]) − ln(close_eurusd[t])`. **Statistical tool**: OLS (`statsmodels.api.OLS`), regressing
`eurusd_fwd_ret` on `[const, vix_change, dxy_ret]` — identical construction to Hypothesis BB, reused
deliberately (RESEARCH_RULES.md 0.11).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule — identical three-way outcome framing to Hypothesis BB

For each block, fit the OLS model and extract the `vix_change` coefficient's sign and p-value.

- **"Fully explained" outcome**: `vix_change` coefficient NOT significant (p ≥ 0.05) — EUR/USD's own VIX
  relationship is entirely accounted for by the general dollar-dominance effect.
- **"Residual risk-currency effect" outcome**: `vix_change` coefficient significant AND negative — a genuine,
  EUR-specific risk-currency effect exists beyond the dollar's own broad move (EUR/USD falls further than the
  dollar's own general strength alone would imply).
- **"Residual opposite-direction effect" outcome**: `vix_change` coefficient significant AND positive — EUR/USD
  carries some anomalous residual sensitivity in the non-risk-currency direction.

As with Hypothesis BB, this is explicitly not a single-sign SUPPORTED/NOT-SUPPORTED test — the informative
content is which of the three outcomes obtains, reported honestly regardless (RESEARCH_RULES.md 0.20).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_Y_dxy_controlled_vix_decomposition"`, phase 5, trial 25 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw statistical decomposition only — no entry timing, execution modeling, cost analysis, or position sizing.
`dxy_ret` is a contemporaneous, same-window covariate, not a forecasting-usable predictor (identical disclosure
to Hypothesis BB). No causal claim between the dollar's broad move and EUR/USD's own move.
