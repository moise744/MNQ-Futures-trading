# MNQ — Phase 5 — Hypothesis YYYY Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, wrong-signed AND statistically significant — a decisive, informative
contrast with Hypothesis XXXX's own SUPPORTED VIX-level result, not merely another null.

---

## 1. Construction (unchanged from pre-registration)

CBOE SKEW close on trading day *t* (z-scored) vs. MNQ's own RTH range on the next available trading day,
identical model/split structure to Hypothesis XXXX. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_YYYY_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=977)**: `skew_close_z` coefficient = **−29.63**, **p = 0.0000** — significant, but
  **wrong-signed** (predicted positive, matching VIX's own direction; found negative). Raw Pearson
  r = **−0.2488**. R² = 0.062. **FAIL.**
- **Gate 2 (validation)**: not reached — Gate 1 failed decisively, so per the frozen pre-registration the
  2024 validation block was correctly never touched.

## 3. Decision and interpretation

**NOT SUPPORTED — and genuinely decisive, not merely inconclusive.** Elevated SKEW (more tail-hedging demand)
predicts a **smaller**, not larger, forward RTH range — the opposite of both this trial's own predicted
direction and the direction Hypothesis XXXX just confirmed for VIX on the identical outcome variable and
sample.

**This is a materially informative, disclosed contrast, not just another closed candidate**: it distinguishes
"overall implied volatility level predicts forward realized volatility" (confirmed, XXXX) from "tail-hedging
demand specifically predicts it too" (falsified, in the opposite direction, here) — the two options-implied
risk measures do **not** behave the same way as forward-volatility predictors on MNQ, despite both being
broadly "options market pricing in more risk." A plausible, undecided explanation, consistent with known
options-market behavior (not established by this trial alone): SKEW and VIX can decouple or even move
oppositely during periods of already-elevated realized volatility — SKEW often rises during calm periods as
cheap tail hedges are opportunistically accumulated, and can compress once genuine stress and elevated realized
volatility are already underway (the tail risk being hedged against is, in a sense, already realized rather
than still purely prospective). Not tested or resolved further this round (RESEARCH_RULES.md 0.7).

**Practical implication**: closes the SKEW-as-volatility-predictor thread for MNQ. XXXX's own already-SUPPORTED
VIX finding is entirely unaffected — this trial neither weakens nor strengthens it, since VIX and SKEW are
shown here to carry genuinely different, non-interchangeable information for this outcome variable.

**MNQ variant budget: 128 of 135 used, 7 remaining.**
