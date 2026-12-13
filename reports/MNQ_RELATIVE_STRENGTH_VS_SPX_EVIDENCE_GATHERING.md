# MNQ — Relative Strength vs. S&P 500: Momentum or Reversion?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.43)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_relative_strength_vs_spx_evidence_gathering.py`

## 1. Motivation

A genuinely fresh angle never tested under this program: MNQ's own relative strength against the broad market (S&P 500 cash index) — a cross-index relative-value construction, structurally distinct from every prior screen (all of which use MNQ's own internal price/volume/options data exclusively). Daily-resolution only (no intraday SPX/ES data owned by this project), so this predicts MNQ's own forward 1/3/5-*day* return, consistent with this program's established practice for other daily-frequency inputs (COT, VIX9D).

## 2. Mechanism and named loser (Part II §II.6)

**Momentum/persistence**: Nasdaq-100 outperformance reflects a genuine, still-unfolding sector tailwind that continues, with slow-to-rotate broad-market investors the losing side. **Reversion**: relative-strength extremes attract sector-rotation/relative-value flow that erodes the persistence, consistent with the book's own asymmetric-dynamical-liquidity account already used elsewhere in this program. Both tested with equal seriousness.

## 3. Construction

Causal trailing relative-strength = MNQ's own log return minus SPX's own log return over a trailing 5- or 10-day window (tested separately). Forward return = MNQ's own log return over the next 1/3/5 trading days. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| RS window | Block | 1d | 3d | 5d |
|---|---|---|---|---|
| 5d | Dev | −0.0040 (0.91) | −0.0044 (0.90) | +0.0112 (0.76) |
| 5d | Val | −0.0094 (0.80) | +0.0383 (0.29) | +0.0695 (0.054) |
| 10d | Dev | +0.0003 (0.99) | −0.0185 (0.61) | −0.0178 (0.62) |
| 10d | Val | +0.0242 (0.50) | +0.0514 (0.15) | +0.0667 (0.065) |

## 5. Interpretation

**A clean null.** Development shows essentially nothing at any horizon or window choice — correlations near zero and inconsistently signed (r ranges from −0.018 to +0.011), no real effect to be skeptical about. Validation shows a mild, non-significant lean toward momentum/persistence at the 5-day horizon that is at least *consistent* across both relative-strength window choices (r=0.070 at the 5-day window, r=0.067 at the 10-day window) — a near-miss (p=0.054–0.065), not a pass, and with no corresponding development-block signal to support it.

**Classified NULL.** Development's own complete absence of effect means this does not even reach this program's own MARGINAL bar (which requires a real, often-significant development-block effect that fades in validation) — here the pattern is reversed and weaker: nothing in development, a near-miss in validation only. The parameter-consistency of that near-miss (similar magnitude across two window choices) is noted honestly but not escalated, since a single near-miss cell with no supporting development evidence is not a basis for further pursuit (Part I §12).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
