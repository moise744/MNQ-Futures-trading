# MNQ — Phase 5 — Hypothesis WWWW Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED. A clean, decisive dev-block PASS that reverses sign and fails in
validation — this project's own second textbook dev/validation-split cautionary tale in this session (after
Hypothesis NNNN).

---

## 1. Construction (unchanged from pre-registration)

Leveraged Money's own short-side %OI level (not concentration, not net direction, not change) vs. forward
intraday RTH range, using VVVV's own already-verified publish-lag-corrected forecast-window construction. Full
frozen pre-registration: `reports/PHASE5_HYPOTHESIS_WWWW_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=163)**: `lev_short_pct_oi_z` coefficient = **+32.43**, **p = 0.0000** — cleanly,
  decisively significant and correctly signed. **R² = 0.144**, meaningfully higher than VVVV's own joint
  model's residual explanatory power from the concentration term alone. **PASS.**
- **Gate 2 (validation, n=51, 2024)**: coefficient = **−26.87**, p = 0.0861 — **wrong-signed**, and itself
  short of significance even in the wrong direction. **FAIL.**

## 3. Decision and interpretation

**NOT SUPPORTED — and, like Hypothesis NNNN earlier this session, exactly the pattern dev/validation splitting
exists to catch.** A relationship that looked genuinely strong and statistically overwhelming on the
development block (p=0.0000, not merely a near-miss) reversed sign entirely on the held-out 2024 validation
block. This is not a power problem — n=51 is thin but the coefficient's own sign flip, not merely a loss of
significance, is the decisive signal that the dev-block relationship was not stable.

**Two honest, undecided explanations, disclosed rather than resolved (RESEARCH_RULES.md 0.7 — not chased further this
round)**:

1. **Regime-dependence**: MNQ's own market structure (open interest, participant composition, typical range)
   may have genuinely shifted between the 2020-2023 development window and 2024 in a way that changes what a
   given short-side %OI level implies — consistent with, though not the same specific mechanism as, this
   project's own broader documented pattern (on the FX & XAU/USD track) of certain windows behaving as
   statistical outliers relative to a longer development history.
2. **A spurious dev-block artifact**: with COT data starting only in August 2020, the development block itself
   spans just over 3 years of weekly observations (n=163) — plausibly still thin enough for a strong-looking
   in-sample relationship to be a genuine but non-generalizing feature of that specific window, exactly as
   NNNN's own -25%-give-back trail level was.

**A useful cross-trial contrast with VVVV, this session's immediately preceding trial**: VVVV's joint model
found this same level term significant and correctly signed on the SAME dev block (+97.05, p=0.0000) — this
trial's standalone dev-block estimate (+32.43, different scale since no concentration term is co-present) is
consistent with that. **The fact that this dev-block strength does not survive validation here casts a
retrospective shadow on how much weight VVVV's own dev-block-only interpretation should carry too** — though
VVVV itself never reached its own Gate 2, since VVVV's OWN headline term (concentration) failed Gate 1
decisively, so VVVV's own frozen NOT SUPPORTED disposition is unaffected either way (RESEARCH_RULES.md 0.7 — this is a
disclosed cross-trial observation, not a reopening of VVVV).

**Practical implication**: closes the COT-based volatility-conditioning thread for this session — neither
concentration (VVVV) nor the level itself (WWWW) survives both gates. Any future COT-volatility candidate would
need either a materially longer sample (more COT history) or a different, more stable framing to be worth a
further trial — not pursued this round.

**MNQ variant budget: 126 of 135 used, 9 remaining.**
