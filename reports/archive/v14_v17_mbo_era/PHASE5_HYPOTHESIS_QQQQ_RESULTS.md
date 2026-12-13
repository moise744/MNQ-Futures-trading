# MNQ — Phase 5 — Hypothesis QQQQ Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, an essentially exact-zero clean null.

---

## 1. Construction (unchanged from pre-registration)

"Golden Hour" (10:15–11:15 ET) directional persistence: correlation between the window's own first-5-minute
move and its remaining 55-minute move, predicted positive (persistence). Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_QQQQ_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 1,018 qualifying trading days** — one observation per day, matching this hypothesis's own daily-
  resolution raw-edge design (not a per-bar signal count like the intraday-signal-family trials).
- **Gate 1 (dev, statistical)**: r = **+0.0037**, CI = [−0.0719, +0.0803], **p = 0.9384** — correctly signed
  (positive) but the correlation is essentially exactly zero, a decisive null with no ambiguity. **FAIL.**
- **Gate 2 (validation)**: not reached — Gate 1 failed decisively, so per the frozen pre-registration the 2024
  validation block was correctly never touched.

## 3. Decision

**NOT SUPPORTED.** No detectable relationship between the Golden Hour window's own early move and its later
move on MNQ's 2020-2023 development block — the point estimate (0.0037) is close enough to zero, and the CI
wide enough (comfortably straddling zero on both sides), that this reads as a genuinely uninformative null
rather than a near-miss or an underpowered result (n=1,018 is a reasonably large daily-resolution sample).

**Interpretation, not chased further this round (RESEARCH_RULES.md 0.7)**: the specific claim tested here —
directional persistence within this exact window, split exactly at the 5-minute mark — is cleanly falsified.
This does not, by itself, rule out every possible operationalization of a "Golden Hour" effect (a different
window split point, a different total window length, or a magnitude/volatility-based claim rather than a
directional-persistence one are all distinct, untested constructions) — but no further variant of this
specific claim is proposed in this same session; a genuinely different, freshly-motivated construction would
be required for any future attempt in this specific direction.

**MNQ variant budget: 120 of 135 used, 15 remaining.**
