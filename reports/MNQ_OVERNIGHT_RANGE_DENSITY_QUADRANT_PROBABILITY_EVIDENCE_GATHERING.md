# MNQ Overnight Range/Density Quadrant — RTH Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.388)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism.

## 1. Motivation

A genuinely fresh combination exploiting the already-disclosed modest (~10% shared variance) redundancy between the two already-validated overnight magnitude classifiers — overnight range (v22.185/382) and overnight swing-point density (v22.372/381): a night can be wide with FEW turning points (a genuine one-directional trend move) or wide with MANY turning points. This tests whether the DISCREPANCY between the two measures — not either alone — carries directional information into RTH.

## 2. Construction

Reuses the already-verified `overnight_range` and `swing_density` computations verbatim, merged by trade date. TREND night = overnight_range above its own within-block median AND swing_density at or below its own within-block median (a genuine one-directional move); CHOP night = the mirror. `overnight_direction` = sign of the overnight session's own net return; target = sign of the RTH return. Primary output: P(RTH direction matches overnight_direction) vs. null 0.5. CONTINUATION (TREND night) vs. EXHAUSTION/REVERSAL, and no-tendency (CHOP night), tested with equal seriousness.

## 3. Result

| Block | Quadrant | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|---|
| Dev | TREND night | 154 | 0.474 | 0.6820 | −0.000974 | 0.4440 |
| Dev | CHOP night | 141 | 0.532 | 0.4747 | +0.000599 | 0.4140 |
| Val | TREND night | 145 | **0.434** | **0.0427** | −0.000683 | 0.3160 |
| Val | CHOP night | 131 | 0.534 | 0.2400 | −0.000414 | 0.6040 |

This hits exactly the dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags as suspicious (both blocks lean below 50%, i.e., reversal, on TREND nights; only validation clears significance). Per that section's own standing requirement, a year-by-year check was run immediately.

**Year-by-year (TREND night's own P(continuation)):**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 51 | 0.569 | 0.2827 |
| 2021 | 49 | 0.429 | 0.3807 |
| 2022 | 53 | 0.509 | 0.8620 |
| 2023 | 57 | 0.491 | 0.6813 |
| 2024 | 50 | 0.500 | 0.9607 |
| 2025 | 49 | 0.429 | 0.2127 |

The pooled validation significance does NOT survive year-by-year scrutiny: 2020 leans the opposite direction (continuation), 2022/2023/2024 sit essentially exactly at chance, and only 2021/2025 lean reversal (neither individually significant). This is the classic "pooled significance concentrates in/across a subset of years, not a genuinely reproducible per-year effect" pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic).

CHOP-night shows a mild, non-escalated, sign-consistent lean toward continuation in both blocks (0.532, 0.534) — closer to chance than a genuine tendency, neither significant.

## 4. Classification

**NULL for both quadrants.** The TREND-night reversal reading traces substantially to year-to-year noise rather than a robust, reproducible effect — a clean demonstration of the split-sample discipline catching exactly the pattern it exists to catch before any encouraging conclusion was drawn. CHOP-night shows no detectable tendency either way, roughly consistent with (though not a decisive confirmation of) the no-tendency contrast expectation.

## 5. Interpretation

The overnight range/swing-density discrepancy does not, in this operationalization, carry reliable forward directional information for RTH. This closes off this specific fresh combination as a directional lead, though the underlying magnitude classifiers (range, density) remain independently validated for their own already-established purposes.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
