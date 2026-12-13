# MNQ Value Area Width → Next-Day Range — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.199)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A genuinely fresh magnitude (Question A) question using the already-built Value Area infrastructure (v22.75, NULL for the directional re-entry hypothesis): does a narrow prior-day Value Area (tight, volume-weighted consensus around fair value) predict a *wider* following-day RTH range — a "coiled spring" account at the auction-theory level, genuinely distinct from every prior compression/expansion classifier, all of which use a rolling *price-range* statistic rather than a volume-weighted *consensus-width* measure.

**Mechanism (Question A only)**: a narrow Value Area reflects unusually strong one-day consensus about fair value — plausibly fragile and prone to a larger resolution move the next day (coiled spring) once new participation arrives.

## 2. Construction

`scripts/mnq_value_area_width_volatility_evidence_gathering.py`. Reuses the identical coarse volume-profile Value-Area computation from v22.75 verbatim. Value Area width (VAH − VAL) causally normalized by a trailing 20-day average, terciled; target = the following day's own RTH range.

## 3. Result — the mechanism is contradicted; persistence, not coiled-spring

| Block | n days | Narrow-VA mean next-day range | Wide-VA mean next-day range | diff | p |
|---|---|---|---|---|---|
| Development (2020-2022) | 755 | 218.29 pts | 270.68 pts | −52.39 | **0.0027** |
| Validation (2023-2025) | 772 | 234.29 pts | 280.70 pts | −46.40 | 0.0540 |

Both blocks lean the *same* direction — narrow Value Area predicts a **narrower**, not wider, following day — the opposite of the pre-registered coiled-spring account, but fully consistent with the already-validated range-persistence phenomenon (v22.166): a quiet, tightly-consensual day tends to be followed by another relatively quiet day, not a violent resolution.

## 4. Year-by-year replication

| Year | n | diff | p |
|---|---|---|---|
| 2020 | 239 | −78.22 | **0.0040** |
| 2021 | 258 | −55.02 | **0.0067** |
| 2022 | 258 | −29.95 | 0.319 |
| 2023 | 257 | −20.72 | 0.099 |
| 2024 | 259 | −22.03 | 0.307 |
| 2025 | 256 | −120.39 | **0.0167** |

**6 of 6 years lean the same direction (persistence), no dissent, 3 of 6 individually significant** — matching this program's own cleanest replication shape (clustering-ratio, range-persistence, overnight-range).

## 5. Disclosure: correlation with the range-persistence classifier

`scripts/mnq_value_area_width_range_persistence_redundancy_check.py`. The Value-Area-width ratio correlates with the already-validated range-persistence classifier's own daily-mean range_z at r=+0.6525 (r²=0.426, n=1,527) — a substantial, moderate-to-strong overlap (comparable to the overnight-range/overnight-volume relationship, v22.185, r²=0.541), reflecting that both measures respond to the same underlying "quiet day" phenomenon. Not near-total redundancy (unlike VXV/VIX, r²=0.95), but a meaningful shared component — roughly 57% of variance remains distinct.

## 6. Classification

**PROMISING/EXPLORATORY for magnitude.** The pre-registered coiled-spring mechanism is contradicted, not confirmed — but the underlying persistence relationship is real, decisively sign-consistent (6/6 years, no dissent), and adds a genuinely distinct-but-related data channel (volume-weighted consensus width, not raw price range) to this program's own family of magnitude classifiers. Best understood as a corroborating, moderately-overlapping confirmation of the same broader range-persistence phenomenon (§5) rather than a wholly independent seventh classifier — a useful cross-validation that two structurally different operationalizations of "compression" (price-range-based and volume-consensus-based) agree on the same qualitative conclusion. Question A only — no directional claim.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
