# MNQ Short-Horizon Realized-Range Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.166)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Resuming the fourth-independent-edge search. A genuinely fresh Question A (magnitude, not direction — Part I §6) construction never tested in exactly this form on MNQ: does a compressed realized range over a non-overlapping short intraday window predict a *smaller* subsequent-window range (short-horizon volatility persistence/clustering, the standard GARCH-type finding) or a *larger* one (naive mean-reversion)?

**Distinct from every already-tested volatility construction**: the activity-clustering-ratio classifier (v22.1/v22.148) uses the Fano factor (Var/Mean) of trailing *volume*, not realized range directly; VPIN (v22.160) uses a volume-clock, BVC-based order-flow toxicity measure; the original Phase A range-compression screen (v19.4) tested compression predicting a *directional* break, not magnitude. This asks the plain, direct question using raw realized range on genuinely non-overlapping windows — chosen specifically to avoid the autocorrelation-inflation risk of evaluating a rolling window every minute (Part I §14/Part II §II.5's "bets, not bars" discipline).

**Mechanism**: no directional named-loser reasoning is required for a pure magnitude claim (Part I §6) — this is a volatility-clustering fact about liquidity provision (market makers/liquidity providers adjust quoted width in a serially-correlated way as realized activity itself persists over short horizons).

## 2. Construction

`scripts/mnq_range_persistence_short_horizon_evidence_gathering.py`. RTH-only, pure OHLC. Non-overlapping 30-minute bars (high-low range), computed within each trading day separately (a real day-boundary edge case caught and fixed before trusting real-data results: a naive `.shift(-1)` across the concatenated series would silently let the last block of one day pick up the first block of the *next* day as its own "forward" range — verified via a synthetic boundary test before running on real data, applying the same discipline already used for FX_H1/H4/H7 elsewhere). Range causally z-scored against a trailing 20-day rolling distribution (shifted, no lookahead). Bottom-decile z-score defines a "compression" event; target = the immediately following same-day 30-minute block's own range.

## 3. Result — a genuine, decisive two-gate pass

| Block | n compression | n other | mean fwd range \| compression | mean \| other | diff | p |
|---|---|---|---|---|---|---|
| Development (2020-2022) | 966 | 8,688 | 35.69 | 57.79 | −22.10 | **0.0000** |
| Validation (2023-2025) | 985 | 8,856 | 37.52 | 62.35 | −24.83 | **0.0000** |

Both blocks decisively significant, same sign (persistence — compressed blocks stay at roughly 60% of the typical subsequent range), consistent relative magnitude across blocks.

## 4. Level-controlled robustness check

`scripts/mnq_range_persistence_level_controlled_robustness_check.py`. Controls for time-of-day *level* (which 30-minute slot of the RTH day) by demeaning the forward-range target within time-of-day buckets before re-testing.

| Block | Unconditioned diff (p) | Level-controlled diff (p) |
|---|---|---|
| Development | −22.10 (0.0000) | −19.76 (**0.0000**) |
| Validation | −24.83 (0.0000) | −21.62 (**0.0000**) |

**Clears decisively in both blocks** — a cleaner level-controlled result than either the activity-clustering-ratio classifier (v22.1, softened to a validation near-miss at one horizon) or VPIN (v22.160, softened to near-miss at all validation horizons). The effect is only modestly reduced by the control, indicating it is not merely a restatement of ordinary time-of-day volatility seasonality.

## 5. Year-by-year replication

`scripts/mnq_range_persistence_replication_by_year.py`.

| Year | n compression | diff | p |
|---|---|---|---|
| 2020 | 304 | −20.79 | **0.0000** |
| 2021 | 330 | −20.19 | **0.0000** |
| 2022 | 330 | −22.78 | **0.0000** |
| 2023 | 328 | −14.63 | **0.0000** |
| 2024 | 329 | −21.24 | **0.0000** |
| 2025 | 327 | −38.45 | **0.0000** |

**6 of 6 years individually significant, no dissenting year** — matching the clustering-ratio classifier's own 6/6-year replication (v22.1) as the cleanest possible replication shape this program's own methodology can produce.

## 6. Classification

**PROMISING/EXPLORATORY for the magnitude claim, decisively.** A third, independent confirmation — from a wholly distinct construction family (raw realized range, non-overlapping windows) — that MNQ exhibits genuine, robust short-horizon volatility clustering/persistence, joining the activity-clustering-ratio classifier and VPIN as this program's own strongest magnitude findings. Explicitly Question A only — makes no directional claim and must never be restated as one (Part I §6). Not escalated to formal registration this session; a reasonable future direction (not pursued here) would be testing whether this classifier, like clustering-ratio before it, can serve as a genuine directional-regime conditioner for an already-identified directional candidate.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
