# MNQ — Phase 5 — Hypothesis DDDDD Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, exactly the a priori most-likely outcome named in the pre-registration
itself — gold's own standalone predictive power is substantially explained by VIX, not independent of it.

---

## 1. Construction (unchanged from pre-registration)

Joint OLS regression combining VIX level and XAU/USD's own realized range, both predicting MNQ's own RTH
range on the same target day, testing whether gold carries independent information net of VIX. Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_DDDDD_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,032)**: `vix_close_z` coefficient = **+47.16**, **p = 0.0000** — strongly significant, as
  expected from Hypothesis XXXX's own already-established result. `gold_range_z` coefficient = **+5.23**,
  **p = 0.1465** — correctly signed but **not significant** once VIX is included. R² = 0.1717 (close to
  XXXX's own standalone R²=0.167, confirming gold adds essentially no incremental explanatory power). **FAIL**
  (gold's own gate).
- **Gate 2 (validation)**: not reached — Gate 1 failed, so per the frozen pre-registration the validation
  block was correctly never touched.

## 3. Decision and interpretation

**NOT SUPPORTED — and exactly the outcome the pre-registration itself named as most likely in advance** (§4:
"outcome (b) is the most likely a priori" given gold's own standalone effect was already known to be
materially weaker than VIX's). This is not a surprising or newly informative null in the way several of this
session's other results were — it is a direct, expected confirmation that gold's own standalone predictive
power (Hypothesis CCCCC) substantially operates through the same underlying signal VIX already captures more
completely, not as an independent channel.

**This does not diminish Hypothesis CCCCC's own standalone validity** — CCCCC remains a correctly closed,
SUPPORTED finding on its own terms (gold's own realized range does predict MNQ's forward range, both gates
independently). What this trial adds is the honest, complete picture: that predictive power is not additive
to VIX's own — once VIX is known, gold's own marginal contribution is not distinguishable from noise.

**Consolidated conclusion, closing out this session's own volatility-source-comparison investigation across
four sources now** (VIX, SKEW, DGS10, gold — three joint-model checks now run: BBBBB against MNQ's own
trailing range, and this trial against gold): **VIX is the single most complete, most independently-informative
forward-volatility predictor for MNQ this project has found.** MNQ's own trailing range (AAAAA) and gold's own
realized range (CCCCC) are each individually real, validated predictors — but neither adds meaningfully once
VIX is already known.

**MNQ variant budget: 133 of 135 used, 2 remaining.**
