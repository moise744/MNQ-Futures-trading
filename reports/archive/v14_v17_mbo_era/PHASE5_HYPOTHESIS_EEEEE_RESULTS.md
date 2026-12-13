# MNQ — Phase 5 — Hypothesis EEEEE Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED. Dev block passed (a genuine, if modest, effect); validation reversed sign
and failed — the identical dev-fails-to-replicate pattern already documented multiple times this session
(e.g., Hypothesis WWWW). VIX's own level, not its change, is confirmed as the stable, reliable driver.

---

## 1. Construction (unchanged from pre-registration)

Joint OLS regression combining VIX's own level and its own day-over-day change, both predicting MNQ's own
forward RTH range, testing whether change carries independent information net of level. Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_EEEEE_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,018)**: `vix_close_z` (level) coefficient = **+47.63**, **p = 0.0000** — strongly
  significant, exactly as established throughout this session. `vix_change_z` coefficient = **+7.28**,
  **p = 0.0340** — correctly signed and (narrowly) significant net of level. **PASS.**
- **Gate 2 (validation, n=258, 2024)**: `vix_close_z` coefficient = **+137.74**, **p = 0.0000** — again
  strongly significant, again a larger magnitude than dev (matching XXXX's own already-observed validation-
  block pattern). `vix_change_z` coefficient = **−3.84**, **p = 0.6877** — **wrong-signed and not
  significant.** **FAIL.**

## 3. Decision and interpretation

**NOT SUPPORTED — the dev-passes/validation-fails pattern this session has already documented several times**
(most directly comparable: Hypothesis WWWW's own Leveraged Money %OI level, which showed an even more dramatic
version of the same shape). **The one consistent, unwavering finding across every single trial in this entire
session's own VIX-level family (XXXX, BBBBB, DDDDD, and now EEEEE) is that VIX's own LEVEL remains rock-solid
significant, at p=0.0000, in every single dev and validation block tested — no exceptions.** The change
component, by contrast, shows only a weak, marginal, non-replicating signal.

**Honest interpretation**: VIX's own absolute level appears to fully capture the relevant forward-volatility
information for MNQ — whatever additional signal a rising-vs-falling VIX might intuitively seem to carry does
not survive out-of-sample testing. This is a clean, decisive closing result for this specific extension of the
project's own strongest finding, not a fragile near-miss worth chasing further.

**This was the final, deliberately last-planned trial this session** (per its own pre-registration's own §4,
chosen specifically to sharpen the project's single strongest finding rather than a fresh speculative guess,
given the scarcity of remaining budget). **Consolidated conclusion for the whole session's own VIX-family
investigation**: VIX's own level (Hypothesis XXXX) is the one clean, stable, twice-independently-confirmed
(dev+validation, plus a 5-year-independent breakdown), fully-adequate forward-volatility predictor for MNQ
this project has found — neither MNQ's own trailing range (AAAAA/BBBBB), gold's own realized range
(CCCCC/DDDDD), nor VIX's own change (EEEEE) adds anything that survives out-of-sample confirmation beyond it.

**MNQ variant budget: 134 of 135 used, 1 remaining.**
