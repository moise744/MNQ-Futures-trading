# XAU/USD Short-Horizon Realized-Range Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.167)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A cross-instrument replication of MNQ's own just-validated range-persistence classifier (v22.166), built entirely fresh for XAU/USD per Part I §2/§22's own cross-asset-independence requirement — no assumption the MNQ result transfers. Distinct from XAU/USD's own already-tested compression screen (v20.15, a directional test), this asks the pure magnitude question on genuinely non-overlapping windows.

## 2. Construction

`scripts/xauusd_range_persistence_short_horizon_evidence_gathering.py`. Full corpus (all sessions — XAU/USD has no single regular session), non-overlapping 30-minute UTC-clock bars; range causally z-scored against a trailing 20-day rolling distribution (shifted, no lookahead); bottom-decile z-score defines a compression event; target = the immediately following 30-minute block's own range. Stale/flat-quote bars excluded (`range > 0`), matching the already-established fix from v20.15.

## 3. Result — decisive cross-instrument replication

| Block | n compression | n other | mean fwd range \| compression | mean \| other | diff | p |
|---|---|---|---|---|---|---|
| Development (2020-2022) | 3,477 | 31,285 | 1.9569 | 3.7165 | −1.7596 | **0.0000** |
| Validation (2023-2025) | 3,542 | 31,876 | 2.7350 | 5.2236 | −2.4886 | **0.0000** |

Both blocks decisively significant, same sign (persistence), consistent relative magnitude (~53-52%, closely matching MNQ's own ~60-65% ratio).

## 4. Year-by-year replication

| Year | n compression | diff | p |
|---|---|---|---|
| 2020 | 1,108 | −2.0665 | **0.0000** |
| 2021 | 1,177 | −1.5804 | **0.0000** |
| 2022 | 1,183 | −1.7075 | **0.0000** |
| 2023 | 1,178 | −1.7048 | **0.0000** |
| 2024 | 1,183 | −2.2511 | **0.0000** |
| 2025 | 1,178 | −3.4666 | **0.0000** |

**6 of 6 years individually significant, no dissenting year** — matching MNQ's own equally clean replication.

## 5. Classification

**PROMISING/EXPLORATORY for magnitude, decisively.** Confirms short-horizon volatility clustering/persistence as a general market-microstructure phenomenon, not an MNQ-specific artifact — now independently established on both instruments this program covers, with the cleanest possible replication shape on each. Explicitly Question A only — makes no directional claim.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
