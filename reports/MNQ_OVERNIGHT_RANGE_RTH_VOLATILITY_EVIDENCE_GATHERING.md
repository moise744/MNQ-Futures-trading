# MNQ Overnight Range → RTH Realized Volatility — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.185)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A genuinely fresh, Question A (magnitude) construction: does an elevated overnight (CME Globex) *price range* predict a larger realized-volatility RTH session the following day? Distinct from the already-validated overnight *volume* version (v22.102, PROMISING/EXPLORATORY) — range and volume are genuinely different data channels that can diverge (a large range on thin volume vs. heavy volume within a tight range both happen in practice) — and distinct from the already-tested XAU/USD Asian-range version (v22.73, NULL there, which used a different session pair and instrument).

**Mechanism (Question A only — no directional claim)**: an elevated overnight range plausibly reflects a genuine, still-unresolved price-discovery event playing out in a thinner-liquidity environment — the same "coiled spring" account already used for the overnight-volume screen, but testing whether the *price* outcome of overnight activity, not merely its volume, is itself predictive.

## 2. Construction

`scripts/mnq_overnight_range_rth_volatility_evidence_gathering.py`. Reuses the identical daily-panel and RTH-realized-volatility infrastructure from v22.102 verbatim — only the overnight metric changes (max-high minus min-low over the overnight window, causally normalized by a trailing 20-day average, terciled).

## 3. Result — a decisive two-gate pass

| Block | n days | low-tercile mean RTH RV | high-tercile mean RTH RV | diff | p |
|---|---|---|---|---|---|
| Development (2020-2022) | 754 | 0.000431 | 0.000831 | +0.000400 | **0.0000** |
| Validation (2023-2025) | 773 | 0.000366 | 0.000679 | +0.000313 | **0.0000** |

Both blocks decisively significant, same sign, consistent relative magnitude (high tercile ≈1.85-1.93× the low tercile in both blocks).

## 4. Year-by-year replication

| Year | n | diff | p |
|---|---|---|---|
| 2020 | 238 | 0.000541 | **0.0000** |
| 2021 | 258 | 0.000297 | **0.0000** |
| 2022 | 258 | 0.000353 | **0.0000** |
| 2023 | 257 | 0.000198 | **0.0000** |
| 2024 | 259 | 0.000278 | **0.0000** |
| 2025 | 257 | 0.000472 | **0.0000** |

**6 of 6 years individually significant, no dissenting year, every one at p=0.0000** — matching the cleanest possible replication shape this program has produced (the same shape as clustering-ratio, VPIN, and range-persistence).

## 5. Disclosure: correlation with the overnight-volume classifier (v22.102)

`scripts/mnq_overnight_range_volume_redundancy_check.py`. The overnight-range ratio and the overnight-volume ratio (v22.102) correlate at r=+0.7354 (r²=0.541, n=1,527, full 2020-2025 history) — a substantial, expected relationship (both respond to the same underlying overnight activity), but well short of the near-perfect redundancy this program has previously flagged for genuinely duplicate constructions (e.g. the archived VXV/VIX spread check, r=0.977). Roughly 46% of the range ratio's own variance is *not* explained by the volume ratio, leaving genuine room for incremental information — this is reported as a meaningful partial overlap, not treated as either fully independent or fully redundant.

## 6. Classification

**PROMISING/EXPLORATORY for magnitude, decisively.** A genuinely distinct data channel from the already-validated overnight-volume version, joining clustering-ratio, VPIN, and range-persistence (both instruments) as this program's own magnitude-classifier toolkit — though disclosed as substantially, not fully, correlated with the overnight-volume classifier (§5), so this is best understood as a related but incrementally informative confirmation of the same "coiled spring" account, not a wholly independent fifth signal. Explicitly Question A only — makes no directional claim.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
