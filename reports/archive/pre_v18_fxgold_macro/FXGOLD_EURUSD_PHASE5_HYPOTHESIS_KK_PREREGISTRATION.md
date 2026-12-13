# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis KK Pre-Registration: Chicago Fed National Activity Index (CFNAI) — Broad Composite Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 37 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of GBP/USD Hypothesis JJ
(`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_JJ_RESULTS.md`), which found a genuine wrong-signed development-block
near-miss (p=0.0651) alongside an independently significant, correctly-signed validation-block pass
(p=0.0478) — overall NOT SUPPORTED per the frozen two-gate rule, but interesting enough to motivate resolving
whether this shape is GBP/USD-specific or generalizes, matching this track's own established practice.

## 1. Candidate and mechanism family — identical construction to GBP/USD-JJ, no new data needed

Identical predictor and mechanism to GBP/USD-JJ: the Chicago Fed National Activity Index (`CFNAI`), a broad
composite/diffusion index built from 85 individual monthly indicators, distinct in construction TYPE from
every single-series discount-rate-channel predictor already tested (RSAFS, INDPRO, HOUST, UMCSENT, JTSQUR,
ICSA, BOPGSTB). Reuses `data/external_macro/fred_cfnai.csv`, already downloaded — no new data acquisition
needed. **Predicted sign for EUR/USD (USD-per-EUR quoting convention): negative** — CFNAI rising (dollar
strengthening per the same discount-rate channel already established) correlates with EUR/USD *falling*.

**Named participant**: unchanged — rate-sensitive global capital repricing US Fed-policy expectations off a
broad monthly composite activity release.

## 2. Construction — frozen, identical to GBP/USD-JJ

The predictor is the **raw month-over-month level** of CFNAI (already a standardized, zero-centered diffusion
index — differencing it would discard, not clarify, its own intended interpretation, per GBP/USD-JJ's own
disclosed reasoning). Monthly EUR/USD closes resampled from the canonical M1 corpus (`resample(minute, "MS")`).
`fwd_ret[m] = ln(close[m+1]) − ln(close[m])`.

**Statistical tool**: Pearson correlation between `cfnai_level[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed negative. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_KK_cfnai_composite_activity"`, phase 5, trial 37 of the declared 40. USD/JPY's
own critical scarcity (2 remaining) means a USD/JPY replication is deferred unless this result is genuinely
compelling.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from GBP/USD-JJ is assumed to transfer here (RESEARCH_RULES.md 0.12) — a genuinely independent test on this pair's own
data.
