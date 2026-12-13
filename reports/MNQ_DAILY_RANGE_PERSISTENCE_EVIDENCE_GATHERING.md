# MNQ Daily RTH Range Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.379)
**Track:** Track B, autonomous continuation (fresh magnitude classifier at a new timescale)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A genuinely fresh Question A (magnitude) construction: does a day's own full RTH range level predict the FOLLOWING full trading day's own RTH range? This tests whether the already-validated short-horizon range-persistence phenomenon (v22.166, PROMISING/EXPLORATORY, decisive two-gate pass, 6/6-year replication at a 30-minute non-overlapping window scale) also holds at a materially coarser, full-daily timescale, never directly checked before. Also distinct from the overnight-range-to-RTH-volatility family (v22.185/186), which tests one SESSION predicting a DIFFERENT session on the same calendar day, not one full RTH day predicting the immediately following full RTH day.

## 2. Construction

RTH-only, pure OHLC. Daily RTH range (max high − min low) causally normalized by a trailing 20-day rolling average (shifted one day, no lookahead), terciled within each block; forward target = the FOLLOWING trading day's own RTH range. Question A (magnitude) ONLY, no directional claim.

## 3. Result — a genuine two-gate pass

| Block | n LOW-range days | n HIGH-range days | LOW mean next-day range | HIGH mean next-day range | diff | p |
|---|---|---|---|---|---|---|
| Dev | 252 | 252 | 215.00pt | 271.57pt | +56.57 | **0.0013** |
| Val | 257 | 257 | 230.76pt | 292.83pt | +62.07 | **0.0060** |

Both blocks decisively significant, same direction (persistence — a high-range day is followed by a materially larger range the next day than a low-range day), consistent relative magnitude (~26% and ~27% larger).

**Year-by-year replication:**

| Year | n LOW | n HIGH | diff | p |
|---|---|---|---|---|
| 2020 | 80 | 80 | +96.70 | **0.0000** |
| 2021 | 86 | 86 | +62.01 | **0.0007** |
| 2022 | 86 | 86 | +18.53 | 0.537 (ns, correctly signed) |
| 2023 | 86 | 86 | +21.58 | **0.0467** |
| 2024 | 86 | 86 | +19.25 | 0.351 (ns, correctly signed) |
| 2025 | 86 | 85 | +150.24 | **0.0040** |

**All 6 years positively signed (persistence), no dissenting year — 4 of 6 individually significant.**

## 4. Classification

**PROMISING/EXPLORATORY for the magnitude claim** — a genuine, well-corroborated two-gate pass extending the already-validated short-horizon range-persistence phenomenon (v22.166, v22.167 on XAU/USD) to a materially coarser daily timescale, with no sign dissent across 6 individual years. Explicitly Question A ONLY, no directional claim. Joins this program's own established family of magnitude classifiers as an incremental, cross-timescale confirmation of the same underlying volatility-clustering account rather than a standalone new mechanism.

## 5. Interpretation

Confirms that MNQ's own realized-volatility clustering is not confined to the ~30-minute scale it was originally documented at — it persists through the full-session resolution as well, consistent with a genuinely multi-scale (not a single-timescale-specific) volatility-clustering phenomenon.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
