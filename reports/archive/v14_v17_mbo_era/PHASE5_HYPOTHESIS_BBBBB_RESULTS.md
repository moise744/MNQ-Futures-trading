# MNQ — Phase 5 — Hypothesis BBBBB Results

**Date:** 2026-08-23
**Status:** CLOSED — ★ SUPPORTED ★ — VIX carries independent forward-volatility information for MNQ, net of
MNQ's own trailing range, in both the development and validation blocks. **The THIRD supported hypothesis of
the MNQ Scalping Edge Discovery sub-direction this session**, and a genuinely richer, dual-predictor finding.

---

## 1. Construction (unchanged from pre-registration)

Joint OLS regression combining VIX level (day *t*) and MNQ's own trailing RTH range (day *t*), both predicting
MNQ's own forward RTH range on the next available trading day. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_BBBBB_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,018)**: `vix_close_z` coefficient = **+28.07**, **p = 0.0000**. `trailing_rth_range_z`
  coefficient = **+45.61**, **p = 0.0000** — **both terms independently significant net of each other.**
  **R² = 0.2847** — the highest single R² of any regression this entire session (exceeding AAAAA's own
  standalone R²=0.238 and XXXX's own standalone R²=0.167). **PASS** (VIX's own gate).
- **Gate 2 (validation, n=258, 2024)**: `vix_close_z` coefficient = **+137.21**, **p = 0.0000** — strongly
  significant, a materially *larger* magnitude than the dev-block coefficient (consistent with XXXX's own
  already-observed validation-block coefficient scale). `trailing_rth_range_z` coefficient = **−0.98**,
  **p = 0.9041** — **essentially exactly zero, not remotely significant**, once VIX is included. R² = 0.176
  (essentially identical to XXXX's own standalone validation R², since trailing range now contributes
  nothing extra). **PASS** (VIX's own gate).

## 3. Decision and interpretation

**SUPPORTED, per the frozen decision rule (VIX's own coefficient, gated in both blocks) — and genuinely
informative beyond the headline pass/fail, per the pre-registration's own explicit commitment to report all
four possible interpretive outcomes honestly.**

**The dev and validation blocks tell two genuinely different, both disclosed, stories — neither glossed over
in favor of the other**:

- **In the development block, this trial's own outcome (c) obtains**: "both significant — a genuinely richer
  two-factor forecast, worth developing." VIX and MNQ's own trailing range each contribute real, independent
  information, and combined they produce this session's own strongest single regression fit (R²=0.285).
- **In the validation block, this trial's own outcome (a) obtains instead**: "VIX significant, trailing range
  not — VIX carries the real information, trailing range was [partially] a proxy for it." Once VIX is known,
  MNQ's own trailing range adds essentially nothing further in 2024 specifically — its own p-value rises from
  a decisive 0.0000 (as a standalone predictor, Hypothesis AAAAA's own Gate 2) to an entirely uninformative
  0.9041 once VIX enters the model.

**A coherent, disclosed reading, not established with certainty**: MNQ's own trailing-range signal
(Hypothesis AAAAA) may be capturing information that is, at least in the more recent validation period,
substantially a downstream echo of the same broad-market volatility conditions VIX already reflects more
directly and more completely — consistent with AAAAA's own already-disclosed observation that its relationship
attenuated materially from dev to validation (R² 0.238→0.054) while XXXX's own VIX relationship stayed
remarkably stable (R² 0.167→0.176) across the identical two blocks. **VIX, not MNQ's own trailing range, is
the more fundamental, more stable driver of forward MNQ volatility** — a genuinely useful practical conclusion
for any future combined volatility model: VIX alone is very likely sufficient; adding MNQ's own trailing range
provides meaningful extra explanatory power historically (dev block) but that extra contribution is not shown
to be reliable out-of-sample.

**Explicitly scoped per RESEARCH_RULES.md 0.2: a raw EDGE-layer finding, not a trading signal**, even with this
richer, dual-predictor structure. Closes this session's own volatility-forecasting investigation with a clear,
practical recommendation for any future Stage 2 work: **VIX level alone is the most defensible, stable
single-predictor forward-volatility signal this project has found for MNQ this session** — not chased into an
actual entry/execution-layer strategy in this same trial (RESEARCH_RULES.md 0.7/0.20).

**MNQ variant budget: 131 of 135 used, 4 remaining.**
