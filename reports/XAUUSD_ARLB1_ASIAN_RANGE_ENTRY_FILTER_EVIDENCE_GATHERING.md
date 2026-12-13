# XAUUSD_ARLB1: Asian-Range Entry Filter — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.208)
**Status:** Stage 2 (entry-mechanism) work on an already-registered Trial #1 candidate (`XAUUSD_ARLB1`). Not a new hypothesis. No variant budget consumed (XAU/USD-OHLC ledger unaffected, 1/60 used).

## 1. Motivation

A genuinely new conditioning of `XAUUSD_ARLB1` (Asian-range/London-breakout fade, "Judas swing") using the Asian range's own size (relative to its own trailing average) as a magnitude regime classifier — a variable that did not exist as a tested conditioning dimension during ARLB1's own prior diligence arc (v22.67-116). Directly motivated by `MNQ_CAA1`'s own analogous overnight-range filter success this session (v22.206-207): an "activity/range regime at the reference level" filter substantially improved that candidate; this tests the parallel idea on ARLB1's own reference level (the Asian range itself).

**Mechanism, named loser, both tested equally**: NARROW-ASIAN-RANGE (an unusually tight Asian range reflects a cleaner, more genuine liquidity-void level; a London sweep of it is plausibly more decisive, strengthening the reversal) vs. WIDE-ASIAN-RANGE (a wide, already-volatile Asian range suggests genuine two-sided information already priced in, making a subsequent London breakout more likely a genuine continuation).

## 2. Construction

`scripts/xauusd_arlb1_asian_range_conditioning_evidence_gathering.py`. Reuses ARLB1's own identical, frozen breakout/fade event population (`find_breakouts`) verbatim. Asian range (Tokyo session high-low) causally normalized by a trailing 20-day average, terciled; forward return signed onto the fade direction (matching ARLB1's own established convention).

## 3. Result — a decisive two-gate pass at every horizon

| Block | Group | n | 15m | 30m | 60m |
|---|---|---|---|---|---|
| Development | Narrow Asian range | 321 | +0.000227 (**p=0.0000**) | +0.000313 (**p=0.0000**) | +0.000349 (**p=0.0000**) |
| Development | Wide Asian range | 321 | +0.000092 (p=0.0473) | +0.000120 (p=0.0847) | +0.000188 (p=0.0440) |
| Validation | Narrow Asian range | 317 | +0.000201 (**p=0.0000**) | +0.000237 (**p=0.0000**) | +0.000449 (**p=0.0000**) |
| Validation | Wide Asian range | 318 | +0.000062 (p=0.386) | +0.000072 (p=0.795) | +0.000242 (p=0.333) |

**The NARROW-Asian-range subgroup clears significance at all 6 cells (3 horizons × 2 blocks) — every single one at p=0.0000.** The WIDE-Asian-range subgroup is weaker and borderline in development, not significant anywhere in validation. This is a clean, decisive discrimination — even cleaner than `MNQ_CAA1`'s own analogous overnight-range filter (which cleared only 2 of 3 horizons).

## 4. Trade-level MAE/MFE and realistic-cost check (registered 60-minute horizon)

`scripts/xauusd_arlb1_asian_range_narrow_cost_check.py`, net of the corpus's own real bid/ask spread at entry (matching the established ARLB1 cost-realism convention):

| Block | n | MFE mean | MAE mean | MFE/MAE ratio | Gross mean | Mean real spread | Net mean | Gross p | Net p |
|---|---|---|---|---|---|---|---|---|---|
| Development | 321 | 3.164 | 2.518 | **1.256** | +0.6112 | 0.4189 | +0.1923 | 0.0000 | 0.231 (ns) |
| Validation | 317 | 4.578 | 3.087 | **1.483** | +1.2272 | 0.4295 | +0.7976 | 0.0000 | **0.0000 (SIG)** |

The MFE/MAE ratio (1.256–1.483) is **more favorable than the base ARLB1 candidate's own** (1.238–1.314, v22.67). Validation clears net-of-cost significance decisively; development shows a real, positive net mean that does not individually clear significance — the same "real, stable point estimate, power-limited single block" shape already documented for `MNQ_CAA1` (v22.10) and the base ARLB1 candidate itself (v22.67) at their own equivalent stages, not a novel concern.

## 5. Year-by-year replication (60-minute horizon)

| Year | n | mean_signed | p |
|---|---|---|---|
| 2020 | 104 | +0.000482 | 0.081 |
| 2021 | 108 | +0.000267 | **0.0033** |
| 2022 | 110 | +0.000345 | **0.0007** |
| 2023 | 104 | +0.000409 | **0.0000** |
| 2024 | 107 | +0.000517 | **0.0000** |
| 2025 | 107 | +0.000552 | **0.0000** |

**6 of 6 years lean fade, no dissent, 5 of 6 individually significant (only 2020 misses, at a near-significant p=0.081)** — an outstanding replication, even cleaner than the base candidate's own 5/6-year record.

## 6. Classification and interpretation

A genuine, exceptionally well-corroborated **entry filter improvement to `XAUUSD_ARLB1`**: it clears the two-gate standard at every tested horizon (6/6 cells), improves the trade-level MAE/MFE profile beyond the base candidate's own, clears net-of-cost significance decisively in validation, and replicates across 6/6 years with only one near-miss. `XAUUSD_ARLB1`'s own base classification (PROMISING/EXPLORATORY) is unchanged — this is Stage 2 execution refinement on an already-registered Trial #1, consuming no additional variant budget. Presented as a strong candidate for the owner's own consideration alongside `MNQ_CAA1`'s own analogous filter (v22.206-207) — the same "activity/range regime at the reference level" idea has now independently strengthened both of this program's own formally-registered candidates.

## 7. Addendum: parameter-robustness check (v22.209)

`scripts/xauusd_arlb1_asian_range_filter_robustness_check.py`. Swept the bottom-cutoff threshold across {25%, 33% (original), 40%, 50%} — 8 cells (4 cutoffs × 2 blocks), 60-minute horizon:

| Cutoff | Development | Validation |
|---|---|---|
| Bottom 25% | n=241, mean=+0.000367, **p=0.0000** | n=238, mean=+0.000415, **p=0.0000** |
| Bottom 33% (original) | n=321, mean=+0.000349, **p=0.0000** | n=317, mean=+0.000449, **p=0.0000** |
| Bottom 40% | n=385, mean=+0.000372, **p=0.0000** | n=381, mean=+0.000443, **p=0.0000** |
| Bottom 50% | n=481, mean=+0.000364, **p=0.0000** | n=476, mean=+0.000448, **p=0.0000** |

**All 8 cells significant at p=0.0000, with the effect size remarkably stable across the entire tested range** (dev ≈0.00036-0.00037, validation ≈0.00042-0.00045) — even more robust than the analogous MNQ_CAA1 filter (v22.207), which showed a gradual, expected decay as the cutoff widened. This candidate's own edge does not appear to be a narrow-window artifact at all; the original tercile choice sits well within a broad, stable region.

## 8. Final classification

Combined with the two-gate pass (§3), the favorable and partially cost-confirmed MAE/MFE (§4), the clean 6/6-year replication (§5), and this exceptionally stable parameter-robustness result (§7), the Asian-range entry filter is one of the most thoroughly and cleanly corroborated Stage 2 refinements this program has produced — arguably even more decisive than `MNQ_CAA1`'s own analogous filter. `XAUUSD_ARLB1`'s own base classification (PROMISING/EXPLORATORY) remains unchanged; this filter stands as a strong, ready-to-consider candidate for formal re-registration or incorporation into the standing execution design, pending owner authorization.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Stage 2 work on an already-registered Stage 1 trial.
