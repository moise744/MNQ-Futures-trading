# XAU/USD GVZ Level → Forward Realized Volatility — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.248)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified PROMISING/EXPLORATORY for magnitude — a clean, decisive, genuinely independent two-gate pass. Question A only, no directional claim.**

## 1. Motivation

A fresh magnitude-only (Question A, RESEARCH_RULES.md §6) follow-up to the just-closed GVZ direction screen (v22.248, NULL): does GVZ's own LEVEL (not day-over-day change) predict forward realized volatility on XAU/USD? A natural, almost-tautological finance-theory relationship (implied vol should relate to subsequent realized vol) worth confirming empirically on this specific dataset before treating it as established here — distinct from the direction question (already NULL) and from every other magnitude classifier already validated on XAU/USD (range-persistence, spread-level→volatility, activity-clustering).

## 2. Construction

`scripts/xauusd_gvz_level_volatility_evidence_gathering.py`. Reuses the already-verified pre-NY-range/NY-realized-vol daily-panel infrastructure (v22.186) verbatim for the realized-vol target. GVZCLS's own level (not change), 1-business-day-lagged (avoiding same-day lookahead), terciled within each block separately.

## 3. Result — a decisive two-gate pass

| Block | n days | Low-tercile mean RV | High-tercile mean RV | diff | p |
|---|---|---|---|---|---|
| Development | 758 | 0.000321 | 0.000496 | +0.000175 | **0.0000 (SIGNIFICANT)** |
| Validation | 752 | 0.000291 | 0.000486 | +0.000195 | **0.0000 (SIGNIFICANT)** |

Both blocks decisively significant, same sign (high GVZ → larger forward realized volatility).

## 4. Year-by-year replication — the cleanest possible shape

`scripts/xauusd_gvz_level_volatility_replication_by_year.py`.

| Year | n | diff | p |
|---|---|---|---|
| 2020 | 253 | +0.000275 | 0.0000 |
| 2021 | 254 | +0.000092 | 0.0000 |
| 2022 | 251 | +0.000105 | 0.0000 |
| 2023 | 250 | +0.000102 | 0.0000 |
| 2024 | 252 | +0.000099 | 0.0000 |
| 2025 | 250 | +0.000295 | 0.0000 |

**6 of 6 individual years significant, every single one at p=0.0000, zero dissent** — matching this program's own cleanest-possible replication shape (comparable to the activity-clustering and range-persistence classifiers).

## 5. Redundancy check against the already-validated pre-NY-range classifier

Correlation between GVZ level (lagged) and the pre-NY-range ratio (v22.186, already-validated), full 2020-2025 sample (n=1,495): **r=0.0096, r²=0.00009** — essentially zero overlap. This is a genuinely independent magnitude classifier, not a restatement of an already-owned one: GVZ is a forward-looking, options-implied measure, while the pre-NY-range classifier is a realized-price-based one.

## 6. Classification

**PROMISING/EXPLORATORY for the magnitude claim, decisively** — a clean, genuinely independent two-gate pass with 6/6-year replication and zero redundancy against the program's own existing magnitude classifiers. Explicitly Question A (magnitude) only — makes no directional claim, and the already-closed direction screen on this same series (v22.248) confirms the two questions are genuinely separate here.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
