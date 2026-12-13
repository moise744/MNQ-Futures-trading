# MNQ Low-Volume-Node ("Air Pocket") Crossing — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.172)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Pivoting to a genuinely structural/microstructure construction per Part I §16's own MARKET STATE → EVENT → REACTION shape, after a run of macro/COT linear-correlation screens (v22.169-171, all NULL). The Low Volume Node (LVN) — Market/Auction Profile theory's own "air pocket" concept — is the mirror-image opposite of the already-tested Point of Control (POC, v22.47, NULL) and Value Area re-entry (v22.75, NULL): the price bucket with the *least*, not most, traded volume within a day's own range.

**Mechanism, named loser, both tested equally**: AIR-POCKET/PASS-THROUGH (an LVN reflects demonstrated low participant interest; a revisit should pass through quickly, favoring continuation — participants attempting to fade/defend a thin zone are disadvantaged) vs. MAGNET/FILL (a thin zone represents an unresolved price the market skipped too quickly, drawing price back to properly auction it, favoring reversion).

## 2. Construction

`scripts/mnq_lvn_air_pocket_crossing_evidence_gathering.py`. Reuses the identical coarse volume-profile-binning approach from the already-tested POC screen verbatim, but selects the minimum-volume bucket strictly within the day's own [low, high] range (never a bucket outside the day's own traded range) instead of the maximum. First following-day bar crossing the level defines the event, mirroring the established prior-day-level convention.

## 3. Pooled result — a striking sign flip requiring immediate escalation

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Development (2020-2022) | 386 | −0.000047 (p=0.283) | −0.000117 (p=0.197) | −0.000188 (p=0.090) |
| Validation (2023-2025) | 386 | **+0.000259 (p=0.012)** | **+0.000232 (p=0.014)** | **+0.000254 (p=0.035)** |

Development leans magnet/fill (reversion), not significant. Validation clears significance at **all three horizons** — but with the **opposite sign** (pass-through/continuation). This is an even more suspicious shape than the ordinary same-sign dev-insignificant/validation-significant asymmetry Part I §10 already flags — escalated immediately to a year-by-year check before drawing any conclusion, per that section's own standing requirement.

## 4. Year-by-year replication (15-minute horizon)

| Year | n | mean_signed | p | Lean |
|---|---|---|---|---|
| 2020 | 113 | −0.000472 | **0.0053** | Magnet/fill (SIG) |
| 2021 | 129 | −0.000139 | 0.772 | Magnet/fill |
| 2022 | 144 | −0.000010 | 0.451 | Magnet/fill |
| 2023 | 138 | −0.000080 | 0.966 | Magnet/fill |
| 2024 | 123 | +0.000388 | **0.0000** | Pass-through (SIG) |
| 2025 | 125 | +0.000490 | 0.195 | Pass-through |

**4 of 6 years lean magnet/fill, only 2 (2024-2025) lean pass-through — the two directions disagree, and only one year in each direction is individually significant.** The pooled validation-block significance traces substantially to 2024 alone; 2023 (magnet/fill-leaning, though not significant) actively disagrees with 2024 and 2025 within the same validation block. This is exactly the "pooled significance concentrates in one unusual year" pattern this program has repeatedly documented and calibrated against (v19.30's own placebo diagnostic).

## 5. Classification

**NULL.** No stable, direction-consistent effect across years — the pooled dev/validation sign flip is an artifact of block boundaries interacting with a genuinely unstable year-to-year relationship, not a real, reproducible mechanism. A clean demonstration of the split-sample/year-by-year discipline catching exactly the pattern it exists to catch, before any encouraging conclusion was drawn from the striking pooled validation result.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
