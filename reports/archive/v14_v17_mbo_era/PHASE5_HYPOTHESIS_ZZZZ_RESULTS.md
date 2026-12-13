# MNQ — Phase 5 — Hypothesis ZZZZ Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED. Dev block passed (weakly), validation collapsed toward zero — a genuinely
different failure shape from WWWW's own sign-reversal, but the same overall lesson: a bond-market shock
proxy does not extend the volatility-spillover pattern XXXX confirmed for VIX.

---

## 1. Construction (unchanged from pre-registration)

|10-year Treasury yield day-over-day change| (DGS10, a rate-shock-magnitude measure), z-scored, vs. MNQ's own
RTH range on the next available trading day. Identical model/split structure to XXXX/YYYY. Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_ZZZZ_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,001)**: `abs_dgs10_change_z` coefficient = **+19.82**, **p = 0.0000** — correctly signed
  and significant, but with a materially weaker relationship than XXXX's own VIX result: R² = 0.028 (vs.
  XXXX's 0.167), raw Pearson r = +0.166 (vs. XXXX's +0.409). **PASS, but a much weaker one.**
- **Gate 2 (validation, n=249, 2024)**: coefficient = **+4.96**, **p = 0.6025** — still correctly signed, but
  essentially flat (R² = 0.001, r = +0.033). **FAIL** — the dev-block relationship, already weak, collapses
  toward noise in validation.

## 3. Decision and interpretation

**NOT SUPPORTED.** A genuinely different failure shape from WWWW's own decisive sign-reversal earlier this
session: here the coefficient stays correctly signed throughout, but its own magnitude and significance both
collapse from a weak dev-block pass to an essentially non-existent validation-block relationship. Not a power
problem alone (n=249 is a reasonably sized sample for a daily-resolution test) — the point estimate itself
shrank by roughly 75% (+19.82 → +4.96), not merely losing significance while holding steady.

**Contrasted directly with XXXX's own materially stronger, more stable result on the identical outcome
variable and split**: XXXX's VIX-level relationship held its own strength almost exactly between blocks
(R² 0.167→0.176); this trial's own bond-shock relationship was already the weakest of this session's three
volatility-spillover attempts even at its own best (dev-block R²=0.028, well below XXXX's) and did not survive
at all into validation.

**Practical implication**: this session's own emerging cross-market volatility-spillover pattern (options
market → MNQ range, confirmed for VIX; tail-hedging demand → MNQ range, falsified in the opposite direction
for SKEW; bond-market yield shocks → MNQ range, weak and non-replicating here) is, on balance, **specific to
options-market implied volatility, not a general "any large cross-market shock predicts MNQ range"
phenomenon.** Three genuinely distinct source markets tested (equity options via VIX, equity tail-hedging via
SKEW, the Treasury bond market via DGS10 shocks); only the direct equity-options-implied-volatility measure
(VIX) produced a robust, stable, validated result.

**MNQ variant budget: 129 of 135 used, 6 remaining.**
