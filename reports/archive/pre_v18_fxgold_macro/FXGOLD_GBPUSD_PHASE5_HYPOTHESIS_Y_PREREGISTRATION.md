# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis Y Pre-Registration: OLS Decomposition — Does Broad Dollar Strength Fully Explain GBP/USD's Own VIX Relationship?

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 25 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). Reuses USD/JPY Hypothesis BB's own genuinely new statistical
tool (multiple OLS regression) — a cross-pair replication of BB's own construction (and of EUR/USD-Y's own
identical version), not a new tool.

## 1. Candidate and mechanism family — completing the disambiguation EUR/USD-C first raised, now tested on all three pairs

GBP/USD Hypothesis B (VIX vs. GBP/USD forward return) was, like EUR/USD-C, unable to disambiguate "GBP is a
risk currency" from "USD is a dominant safe haven" — both predict the same sign for this pair. GBP/USD-B's own
result was, in fact, this track's directionally *cleanest* currency-vs-VIX result (every horizon in both
blocks correctly signed, a genuine validation-block near-miss, p=0.0544) — making the disambiguation question
especially relevant here: is sterling's own apparent risk-currency sensitivity a real, GBP-specific effect, or
simply the mechanical reflection of the dollar's own broad strengthening (Hypothesis AA)? This hypothesis
completes the three-pair application of Hypothesis BB's own decomposition tool (USD/JPY-BB, EUR/USD-Y already
run/pending, GBP/USD-Y here).

**Mechanism**: identical framing to EUR/USD-Y — if GBP/USD's own VIX relationship is fully a byproduct of the
dollar's own broad move, the residual `vix_change` coefficient (once `dxy_ret` is controlled for) should not
be significant. If sterling carries its own genuine risk-currency character, a significant negative residual
should remain.

## 2. Construction — frozen, identical statistical tool to Hypotheses BB and Y (EUR/USD)

`vix_change[t] = VIXCLS[t] − VIXCLS[t-1]`. `dxy_ret[t] = ln(DTWEXBGS[t+1]) − ln(DTWEXBGS[t])`. `gbpusd_fwd_ret[t]
= ln(close_gbpusd[t+1]) − ln(close_gbpusd[t])`. **Statistical tool**: OLS (`statsmodels.api.OLS`), regressing
`gbpusd_fwd_ret` on `[const, vix_change, dxy_ret]` — identical construction to Hypotheses BB and EUR/USD-Y,
reused deliberately (RESEARCH_RULES.md 0.11).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule — identical three-way outcome framing to Hypotheses BB and Y

- **"Fully explained" outcome**: `vix_change` coefficient NOT significant.
- **"Residual risk-currency effect" outcome**: significant AND negative.
- **"Residual opposite-direction effect" outcome**: significant AND positive.

Reported honestly regardless of which obtains, per the same non-binary framing as Hypotheses BB and Y
(RESEARCH_RULES.md 0.20).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_Y_dxy_controlled_vix_decomposition"`, phase 5, trial 25 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw statistical decomposition only — no entry timing, execution modeling, cost analysis, or position sizing.
`dxy_ret` is a contemporaneous, same-window covariate, not a forecasting-usable predictor. No causal claim
between the dollar's broad move and GBP/USD's own move.
