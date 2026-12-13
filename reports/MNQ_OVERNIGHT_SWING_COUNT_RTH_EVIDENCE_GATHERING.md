# MNQ Overnight Swing-Point Density → RTH Day Character — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.372)
**Track:** Track B, autonomous continuation (fresh base mechanism, pivoting away from the now-closed BVC/VPIN sequence family this segment)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A genuinely fresh construction, never applied to the overnight session before: the overnight session's own SWING-POINT COUNT (a fractal-complexity/"choppiness" measure, reusing the already-validated K=3 fractal swing-point detector from Phase B screen 1, v19.6, for the first time on overnight bars) as a predictor of the following RTH day's own character. Distinct from every prior overnight-session construction this program has run: overnight high/low LEVEL (v21.6, MARGINAL, a sweep/reclaim level test), overnight RANGE magnitude (v22.185, PROMISING/EXPLORATORY, a single scalar per night), overnight VWAP deviation/position/slope (v22.49/50, v22.343, v22.338), overnight VOLUME (v22.102, PROMISING/EXPLORATORY), overnight ILLIQUIDITY via Roll's estimator (v22.335, MARGINAL) — none of these count the number of distinct directional turning points within the overnight session.

## 2. Two questions, both tested with equal seriousness (Part I §6)

- **Question A (magnitude)**: does a CHOPPY overnight (many swing points, a two-sided battle with no resolution) predict a LARGER or SMALLER forward RTH realized-volatility day than a CLEAN overnight (few swing points, a single directional move)? Both directions plausible — CHOPPY-PREDICTS-VOLATILE (unresolved tension carries into RTH) vs. CHOPPY-PREDICTS-QUIET (the overnight session already exhausted available two-sided interest).
- **Question B (direction)**: does the overnight swing-point count discriminate whether RTH continues or reverses the overnight session's own net (open-to-close) direction? CLEAN-continues vs. CHOPPY-reverses, both tested equally.

## 3. Construction

RTH-only entries/exits (Part I §2's own hard no-overnight-exposure requirement); the overnight session (prior RTH close 16:00 ET through today's RTH open 09:30 ET) is used only to DEFINE the signal, per Part I §19's own explicit overnight-as-context allowance. K=3 fractal swing-point count = the number of confirmed local extrema within that night's own overnight bars, normalized by bar count into a "swing density" (swing count / number of overnight bars), terciled within each block. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Result — Question A (magnitude): a genuine two-gate pass

| Block | n LOW-density | n HIGH-density | LOW mean RTH range | HIGH mean RTH range | diff | p |
|---|---|---|---|---|---|---|
| Dev | 265 | 244 | 199.5pt | 271.9pt | +72.3 | **0.0000** |
| Val | 277 | 243 | 207.2pt | 314.4pt | +107.2 | **0.0000** |

Both blocks decisively significant, same direction (CHOPPY-PREDICTS-VOLATILE), consistent relative magnitude (~36% larger in dev, ~52% larger in validation).

**Year-by-year replication (dev/validation boundary crossed intentionally, per the established practice for a gate-passing candidate)**:

| Year | n LOW | n HIGH | LOW mean | HIGH mean | diff | p |
|---|---|---|---|---|---|---|
| 2020 | 87 | 86 | 188.3pt | 224.0pt | +35.7 | 0.237 (ns, correctly signed) |
| 2021 | 94 | 83 | 165.7pt | 222.9pt | +57.2 | **0.0027** |
| 2022 | 86 | 82 | 267.5pt | 337.3pt | +69.8 | **0.0127** |
| 2023 | 91 | 81 | 171.2pt | 203.7pt | +32.5 | **0.0260** |
| 2024 | 98 | 85 | 213.4pt | 295.7pt | +82.3 | **0.0007** |
| 2025 | 86 | 80 | 271.5pt | 393.6pt | +122.1 | **0.0313** |

**5 of 6 individual years significant, the sixth (2020) correctly signed and directionally consistent, no dissenting year.** A clean, broad replication.

**Redundancy check against the already-validated overnight-range magnitude classifier (v22.185)**: Pearson r(swing_density, overnight_range) = 0.3157, r² = 0.0997 — a modest, not near-total, overlap (~10% of variance shared). The two classifiers are genuinely, largely independent — swing density is measuring choppiness/turning-point frequency, not merely restating the already-known range magnitude.

## 5. Result — Question B (direction): NULL

| Block | Tercile | n | mean(signed RTH ret onto overnight dir) | p |
|---|---|---|---|---|
| Dev | LOW-density | 265 | +0.000501 | 0.430 |
| Dev | HIGH-density | 244 | +0.000798 | 0.313 |
| Val | LOW-density | 276 | −0.000247 | 0.540 |
| Val | HIGH-density | 243 | −0.001356 | 0.101 |

No cell approaches significance; the sign of the effect flips entirely between dev (both terciles weakly continuation-leaning) and validation (both terciles weakly reversal-leaning). Swing density does not discriminate whether RTH continues or reverses the overnight session's own net direction.

## 6. Classification

**PROMISING/EXPLORATORY for the magnitude claim (Question A), decisively** — a genuine two-gate pass with 5/6-year individual significance and no dissenting year, and low (r²≈0.10) redundancy with the already-validated overnight-range classifier, making this a genuinely incremental sixth independent magnitude classifier this program has produced (joining the activity-clustering ratio, VPIN, range-persistence, Roll's implied spread, Corwin-Schultz's estimator, overnight volume, and overnight range itself). Explicitly Question A ONLY — makes no directional claim (§6), and must never be restated as one.

**NULL for the direction claim (Question B)** — consistent with this program's own well-established pattern that a real, well-replicated magnitude classifier does not automatically imply a directional one (e.g. VPIN level PROMISING/EXPLORATORY, VPIN direction NULL, v22.160; Corwin-Schultz level PROMISING/EXPLORATORY, direction NULL, v22.297).

## 7. Interpretation

Following the established practice for a validated magnitude classifier (e.g. v22.1's own clustering ratio, later used as a discriminator/entry-filter for other candidates), this classifier is now available for future conditioning use on already-tested directional candidates, and remains a genuine, standalone Question-A contribution in its own right.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
