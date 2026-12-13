# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis MM Pre-Registration: Chicago Fed National Activity Index (CFNAI) — Broad Composite Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 39 of the declared 40 — **the second-to-last
USD/JPY trial**, spent deliberately, not reflexively. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md
0.20). The third and final leg of a cross-pair replication begun with GBP/USD Hypothesis JJ and EUR/USD
Hypothesis KK, both of which independently found a closely-matched, significant validation-block pass
(r=−0.3369, p=0.0478 and r=−0.3548, p=0.0365 respectively) alongside a wrong-signed, non-significant
development block. **Explicit justification for spending one of USD/JPY's last two trials on this
candidate**: two independently significant, near-identical cross-pair validation-block results is a stronger
signal than most candidates tested this track, clearing the "very-high-confidence" bar USD/JPY's own remaining
budget was explicitly reserved for (per the disclosed reasoning in `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_KK_RESULTS.md`).

## 1. Candidate and mechanism family — identical construction to GBP/USD-JJ and EUR/USD-KK, no new data needed

Identical predictor and mechanism to GBP/USD-JJ and EUR/USD-KK: the Chicago Fed National Activity Index
(`CFNAI`), a broad composite/diffusion index built from 85 individual monthly indicators, distinct in
construction TYPE from every single-series discount-rate-channel predictor already tested on USD/JPY (ICSA,
UMCSENT, RSAFS, INDPRO, HOUST). Reuses `data/external_macro/fred_cfnai.csv`, already downloaded — no new data
acquisition needed. **Predicted sign for USD/JPY (JPY-per-USD quoting convention, the opposite of EUR/USD's
and GBP/USD's own): positive** — CFNAI rising (dollar strengthening per the same discount-rate channel already
established) correlates with USD/JPY *rising* (more yen per dollar).

**Named participant**: unchanged — rate-sensitive global capital repricing US Fed-policy expectations off a
broad monthly composite activity release.

## 2. Construction — frozen, identical to GBP/USD-JJ and EUR/USD-KK except the sign

The predictor is the **raw month-over-month level** of CFNAI (already a standardized, zero-centered diffusion
index). Monthly USD/JPY closes resampled from the canonical M1 corpus (`resample(minute, "MS")`).
`fwd_ret[m] = ln(close[m+1]) − ln(close[m])`.

**Statistical tool**: Pearson correlation between `cfnai_level[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed **positive**. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_MM_cfnai_composite_activity"`, phase 5, trial 39 of the declared 40 — **1 trial
will remain after this one.** No further USD/JPY hypothesis is planned this session regardless of this
result, absent the owner's own explicit direction.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from GBP/USD-JJ or EUR/USD-KK is assumed to transfer here (RESEARCH_RULES.md 0.12) — a genuinely independent test on
this pair's own data, using its own opposite quoting convention.
