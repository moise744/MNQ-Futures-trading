# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis CC Pre-Registration: 10-Year Real Yield (DFII10) vs. Forward USD/JPY Returns

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 29 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new predictor, distinct from the already-closed nominal-yield family

Hypotheses A (DGS10, nominal 10-year yield) and B (DGS2, nominal 2-year yield) were both tested and closed
NOT SUPPORTED across all three pairs early in this session. This hypothesis tests a related but conceptually
distinct predictor: the **10-year Treasury Inflation-Protected Securities (TIPS) real yield** (FRED DFII10,
already owned, `data/external_macro/fred_dfii10.csv`, 2003-present — never previously used on this FX track;
distinct from this project's own MNQ- and XAU/USD-track uses of the same series, per RESEARCH_RULES.md 0.11 data
reuse/0.12 non-transfer). Real yields strip out inflation-expectation effects from nominal yields — a genuinely
different economic construct (the actual expected return on safe US capital, net of inflation), not merely a
re-parameterization of the already-tested nominal-yield family.

**Mechanism**: a higher/rising US real yield is proposed to attract global capital seeking a genuine (not
merely nominal) positive return, appreciating the dollar broadly, including against JPY — the classic real-
interest-rate-differential channel for currency valuation, distinct from the nominal-yield story already tested
and rejected via Hypotheses A/B (which conflates real-rate and inflation-expectation effects). This is also the
specific channel already informally invoked by Kathy Lien seed material for the gold/real-yield relationship
(logged extensively in the XAU/USD track's own Phase 1 work) — tested here fresh for USD/JPY, per RESEARCH_RULES.md
0.12's non-transfer principle, never assumed to carry over from gold's own case.

**Named participant**: global fixed-income/reserve-manager capital reallocating toward higher-real-yield US
assets — the same class of flows already invoked by the nominal-yield hypotheses, now isolated to the real-
rate component specifically.

**Sign, stated in advance**: **positive** — rising DFII10 (US real yield) is predicted to correlate positively
with USD/JPY's own forward return (dollar strengthens against JPY as real yields rise), matching Hypothesis A's
own sign convention.

## 2. Construction — frozen

`dfii10_change[t] = DFII10[t] − DFII10[t-1]`. `usdjpy_fwd_ret[t] = ln(close[t+1]) − ln(close[t])` (identical
target construction to every prior USD/JPY macro-predictor hypothesis — A, B, C, F, etc. — reused deliberately,
RESEARCH_RULES.md 0.11). Three horizons reported (1d primary, 5d, 10d secondary, per this track's own established
convention for macro-predictor tests), decisive only on the 1-day primary horizon per the pre-registered rule.

**Statistical tool**: `block_bootstrap_correlation` (`engine/features/significance.py`), identical to Hypothesis
A's own construction.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block, 1-day primary horizon): block-bootstrap correlation, α=0.05, one-tailed positive. Gate 2
(validation block): identical construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_CC_dfii10_real_yield"`, phase 5, trial 29 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No claim
that this predictor behaves the same way it may on XAU/USD or MNQ (RESEARCH_RULES.md 0.12) — tested fresh on this
project's own independently-verified USD/JPY data. Given this session's own already-confirmed 2022-2024
USD/JPY-specific statistical-outlier regime, any dev-fail/validation-pass or unstable cross-block pattern here
would be read with the same caution already applied to Hypotheses A/D/E/W, not treated as decisive on its own.
