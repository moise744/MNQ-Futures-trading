# MNQ Phase 5 — Hypothesis SSSSSS Pre-Registration: Joint GEX + VIX + MNQ's Own Trailing Range Model

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A direct, well-motivated
extension of the just-validated Hypothesis RRRRRR (GEX alone, ★ SUPPORTED ★), following this project's own
already-established practice for extending a new predictor into a joint model once it clears its own
standalone test (mirroring H_XXXX→H_BBBBB and H_NNNNNN→H_OOOOOO→H_QQQQQQ) — this is not a fresh ad-hoc
price-geometry grind, it is the natural next step in the same newly-opened information-source vein the
freeze document's own 5-point bar was designed to encourage.

## 0. Check against the freeze document's own 5-point bar

Same information source and mechanism as RRRRRR (points 1-2 already cleared there, unchanged). **Point 3, free
Discovery-phase due diligence on the dev block**: a 3-way OLS regression of MNQ's forward RTH range on
z-scored GEX, z-scored VIX, and z-scored MNQ's own trailing (prior-day) RTH range found **all three terms
independently significant** (GEX coef=−19.36, t=−5.57, p<0.0001; VIX coef=+23.55, t=6.59, p<0.0001; own
trailing range coef=+39.84, t=11.12, p<0.0001), joint R²=0.306 — the highest joint-model R² any construction
on this track has produced (exceeding H_BBBBB's own already-published dev R²=0.2847). GEX survives fully
independently alongside BOTH already-validated predictors, not merely alongside VIX alone (already checked in
RRRRRR's own pre-registration). **Point 4**: this specific 3-way combination has never been tested before —
genuinely blind validation remains possible. **Point 5**: this is a natural, evidence-earned extension of an
already-validated new predictor, not spent reflexively.

## 1. Mechanism (RESEARCH_RULES.md 0.6)

Unchanged from RRRRRR — dealer gamma-hedging flows (GEX) are a real, distinct information source from both
options-implied volatility pricing (VIX) and MNQ's own recent realized-volatility persistence (own trailing
range). This trial tests whether all three combine additively, i.e. whether GEX's own contribution is
genuinely orthogonal to (not merely partially overlapping with) both of the other two already-established
predictors simultaneously — a stricter, more demanding test than RRRRRR's own pairwise check against VIX
alone.

## 2. Construction — frozen, no parameter search

1. **Predictors**, each z-scored using dev-block-only mean/std, frozen and applied unchanged to validation:
   - `gex_z`: GEX as of the most recent SqueezeMetrics-published date strictly before the target trading day
     (identical to RRRRRR's own construction).
   - `vix_z`: VIX's own close as of the most recent trading day strictly before the target day (identical to
     the already-established H_XXXX/H_BBBBB convention).
   - `own_trailing_range_z`: MNQ's own RTH range on the immediately preceding trading day (identical to the
     already-established H_AAAAA/H_BBBBB convention).
2. **Target**: MNQ's own forward RTH range for the target trading day (identical to RRRRRR/H_AAAAA/H_BBBBB).
3. **Test**: `statsmodels.api.OLS`, three predictors plus a constant, fit separately on the dev block (frozen)
   and then re-fit on validation using the SAME (dev-block) z-scoring parameters — matching the exact,
   already-established H_BBBBB/H_OOOOOO convention for a joint model.

## 3. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2020-01-01 → 2023-12-31)**: GEX's own coefficient must be negative AND its own p-value must
  be < 0.05, in the 3-predictor joint model (the other two coefficients' own significance is reported but not
  gating, matching the established convention that this trial's own decision is specifically about whether
  GEX itself remains supported once the fullest already-validated context is controlled for).
- **Gate 2 (validation, 2024-01-01 → 2024-12-31, genuinely blind)**: GEX's own coefficient must be negative AND
  its own p-value must be < 0.05, in the identical 3-predictor joint model, using the SAME dev-block-frozen
  z-scoring parameters.
- Both gates required for SUPPORTED.

## 4. Self-test plan

A synthetic panel with a known exact 3-predictor linear relationship (including a known GEX coefficient) and
one deliberately irrelevant, uncorrelated fourth column, verifying the OLS recovers the true GEX coefficient's
own sign and that the z-scoring/lag-alignment logic is applied correctly before touching real data.

`hypothesis_id="SSSSSS_joint_gex_vix_ownrange_mnq"`, phase 5, next trial in the declared 175-trial MNQ budget
(174th genuine trial if it proceeds — 173 of 175 used, 2 remaining as of RRRRRR).
