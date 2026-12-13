# MNQ: Multi-Day (3-Day-Window) Extreme-Move Reversal — the Largest-Magnitude Candidate Found This Session

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.128)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Directly motivated by the current search's own accumulated lesson: several intraday candidates failed on cost because their own gross magnitude was too small.

## 1. Construction

A genuinely fresh multi-day-timeframe construction: a causal, trailing 3-day cumulative return, z-scored against a trailing 60-day rolling std of the same series, top/bottom decile defines an extreme event; forward 3-day and 5-day cumulative return signed onto the extreme move's own direction. `scripts/mnq_multiday_extreme_move_reversal_evidence_gathering.py`, `scripts/mnq_multiday_extreme_move_replication_by_year.py`. Genuinely distinct from the already-tested Monday-range weekly breakout (v22.127, NULL, a level-break construction) and from every intraday extreme-move screen (5-minute bars) — this is a magnitude-based event at daily resolution.

**Mechanism, named loser**: REVERSAL (capitulation/euphoria overshoot, correcting as forced flow exhausts) vs. CONTINUATION (a genuine, still-unfolding repricing), both tested equally.

## 2. Result — pooled two-block test

| Block | n | 3d | 5d |
|---|---|---|---|
| Dev | 144 | **p=0.0073** (reversal, ≈−63pt) | **p=0.0220** (reversal, ≈−76pt) |
| Validation | 156 | not sig. (reversal, ≈−36pt) | not sig. (reversal, ≈−32pt) |

**This is by far the largest-magnitude candidate found this session** — gross point moves of 30-75 points per trade, roughly 20-50x larger than the intraday candidates tested in this same search (which mostly ranged 0.02-2 points and repeatedly failed on cost). Development is decisively significant at both horizons; validation stays correctly (reversal) signed at both horizons but does not reach significance.

## 3. Year-by-year replication (5-day horizon)

| Year | n | mean (points) | p | Lean |
|---|---|---|---|---|
| 2020 | 40 | ≈−122pt | **0.0150** | reversal, significant |
| 2021 | 52 | ≈−61pt | 0.406 | reversal |
| 2022 | 52 | ≈−141pt | **0.0270** | reversal, significant |
| 2023 | 52 | ≈+2pt | 0.970 | essentially flat |
| 2024 | 52 | ≈−77pt | 0.412 | reversal |
| 2025 | 52 | ≈−65pt | 0.758 | reversal |

**5 of 6 years lean reversal** (2023 is essentially flat, not a genuine dissent), with the two individually-significant years both falling in development (2020, 2022). The three validation years show real, large point-estimate magnitudes (−77, −65, and a near-zero year) but none individually significant given the small per-year sample (n≈52).

## 4. Classification

**MARGINAL** — does not clear the two-gate standard (validation's pooled result never reaches significance), the same recurring shape this program has documented extensively. However, this is flagged prominently as **the most economically material MARGINAL candidate found this session**, purely on the basis of gross magnitude: even validation's own non-significant point estimates (30-75 points) dwarf the disclosed 1.5-point MNQ round-turn cost by more than an order of magnitude, meaning cost-net tradability is not the binding constraint here the way it was for every other candidate tested this session — the binding constraint is purely the small per-year sample size (n≈40-52/year, a genuine, disclosed power limitation of any once-per-extreme-3-day-window construction). A candidate worth prioritizing for a future formal MAE/MFE trade-level analysis and cost-net check, distinct from the small-magnitude candidates this session's search has otherwise been closing out.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
