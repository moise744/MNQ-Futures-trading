# MNQ 30-Minute Block Direction — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.390)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism.

## 1. Motivation

The DIRECTION analog of the already-validated 30-minute realized-range persistence classifier (v22.166/167, PROMISING/EXPLORATORY for magnitude, Question A only): at the identical non-overlapping 30-minute intraday granularity, does a block's own net DIRECTION (not its magnitude) predict the immediately following same-day block's own direction? Distinct from the daily-resolution lag-1 return autocorrelation screen (v22.364, MARGINAL) and every 1-minute-bar streak construction — this is the first direct test of directional persistence at exactly the granularity where magnitude persistence is already established.

## 2. Construction

Reuses the identical `build_signal()` non-overlapping 30-minute same-day block infrastructure from v22.166 verbatim (day-boundary-respecting, no lookahead across the overnight gap); `block_direction` = sign(block close − block open); target = the immediately following same-day block's own direction. Primary output: P(next block continues current block's direction) tested against a null of 0.5 via block-bootstrap on the binary match indicator ("bets," one observation per block-pair). CONTINUATION vs. REVERSAL tested with equal seriousness.

## 3. Result — a decisive, extremely well-powered NULL

| Block | n block-pairs | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|
| Dev | 9,850 | 0.500 | 0.9880 | +0.000017 | 0.5267 |
| Val | 9,801 | 0.498 | 0.7853 | −0.000008 | 0.7513 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 3,258 | 0.510 | 0.2833 |
| 2021 | 3,278 | 0.493 | 0.4100 |
| 2022 | 3,290 | 0.498 | 0.8220 |
| 2023 | 3,266 | 0.515 | 0.0967 |
| 2024 | 3,278 | 0.491 | 0.3060 |
| 2025 | 3,244 | 0.491 | 0.2953 |

Every single cell — both blocks and all 6 individual years — sits within a narrow 0.49–0.52 band around exactly 50%, with tight confidence intervals given the very large sample (n≈9,800/block, 3,200+/year). None approaches significance.

## 4. Classification

**NULL, decisively.** One of the most confidently negative results in this program's own record given the statistical power involved (n≈19,664 total block-pairs) — not an underpowered absence of evidence.

## 5. Interpretation

A genuinely informative contrast with the already-established magnitude finding at the identical granularity: 30-minute realized RANGE persists (a compressed block tends to be followed by another compressed block, v22.166/167), but 30-minute DIRECTION does not (a block moving up is no more or less likely to be followed by another up-block than a fair coin flip). This is consistent with, and reinforces, this program's own repeated cross-cutting finding (v22.31, and now also v22.372/381's own same-night-vs-direction split) that MNQ's own genuinely persistent structure lives almost entirely in the magnitude/volatility dimension, not the direction dimension, at the intraday timescales this program has tested.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
