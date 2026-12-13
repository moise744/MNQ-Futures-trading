# MNQ — Phase 5 — Hypothesis AAAAA Results

**Date:** 2026-08-23
**Status:** CLOSED — ★ SUPPORTED ★ — both gates pass decisively. The SECOND supported hypothesis of the MNQ
Scalping Edge Discovery sub-direction this session, and the strongest single R² of any regression tested this
entire session.

---

## 1. Construction (unchanged from pre-registration)

MNQ's own trailing RTH range (day *t*) predicting its own forward RTH range (day *t+1*) — a direct
volatility-clustering (ARCH/GARCH-style) self-persistence test, using no external data at all. Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_AAAAA_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,032)**: `trailing_rth_range_z` coefficient = **+57.97**, **p = 0.0000**. **R² = 0.238** —
  the strongest single R² of any regression tested by this project's own MNQ Scalping Edge Discovery
  sub-direction this session, exceeding even Hypothesis XXXX's own VIX-based result (R²=0.167). Raw Pearson
  r = **+0.4883**. **PASS.**
- **Gate 2 (validation, n=258, 2024)**: coefficient = **+27.63**, **p = 0.0002**. R² = 0.054. Raw Pearson
  r = **+0.2325**. **PASS**, though materially weaker than the dev-block relationship (a genuine, disclosed
  attenuation, not a reversal or collapse to noise).

## 3. Decision and interpretation

**SUPPORTED, per the frozen two-gate rule (RESEARCH_RULES.md 0.20) — disclosed exactly as pre-registered: this is one
of the least surprising results tested this entire session, not overstated as a novel discovery.**

Volatility clustering is among the most well-documented stylized facts in all of financial time-series
analysis (the basis of the entire ARCH/GARCH modeling literature). This trial's own honest scope statement,
written before any result was seen, said as much explicitly: "the value of this specific trial is narrow...
confirming the relationship holds, with what magnitude, and how stably, for this project's own specific MNQ
1-minute-derived RTH-range construction and split... rather than a novel mechanism discovery." That is
precisely what this result delivers — genuine, formal confirmation, with a quantified, project-specific
magnitude, not a new mechanism.

**A useful, honest comparison with Hypothesis XXXX (VIX)**: unlike XXXX's own remarkably stable relationship
(R² nearly identical between dev and validation, 0.167 → 0.176), this trial's own relationship attenuates
materially from dev to validation (R² 0.238 → 0.054) — still decisively significant in both blocks, but a
weaker, more typical dev/validation shape than XXXX's own unusually stable result. **This is itself
informative**: it suggests MNQ's own trailing-range signal, while real and strong in-sample, may carry
somewhat less consistently reliable forward-looking information across regime changes than VIX's own
cross-market signal — a disclosed, honest nuance, not glossed over merely because both trials cleared their
own gates.

**Explicitly, honestly scoped per RESEARCH_RULES.md 0.2: a raw EDGE-layer finding, not a trading signal.** Establishes
that MNQ's own recent range genuinely predicts its own forward range — no direction or entry rule implied.
Directly complementary to Hypothesis XXXX: a future combined volatility-forecast model using both trailing
MNQ range and VIX level jointly (an OLS-decomposition test, matching the multivariate approach already
established this session for VVVV/WWWW) is a legitimate, well-motivated future candidate, not pursued in this
same trial (RESEARCH_RULES.md 0.7/0.20).

**MNQ variant budget: 130 of 135 used, 5 remaining.**
