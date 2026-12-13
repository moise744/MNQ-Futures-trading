# MNQ: Yield Curve Slope Change (TNX−IRX) as a Direct Predictor

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.142)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Tested on independent merit.

## 1. Construction

The yield curve's own SHAPE (10-year minus 3-month, TNX−IRX, the classic recession-predictor inversion spread) — genuinely distinct from any single rate's own level or change already tested (DGS10/DGS2/DFII10, v22.87-91). `scripts/mnq_yield_curve_slope_change_evidence_gathering.py`. Disclosed coverage limitation: IRX/TNX data covers 2020-2023 only, narrower split used (dev 2020-2021, validation 2022-2023).

**Mechanism, named loser**: INFORMATION-TRANSMISSION (a flattening/inverting curve reflects building recession-risk pricing that equities catch up to) vs. already-priced-in, both tested equally. Staleness-gate expectation disclosed up front for this famous macro relationship.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev (n=514) | not sig. (confirms) | not sig. (contradicts) | not sig. (confirms) |
| Validation (n=514) | not sig. (contradicts) | not sig. (contradicts) | not sig. (contradicts) |

No significance anywhere; development's own sign is internally inconsistent, validation leans consistently (but non-significantly) the wrong way.

## 3. Classification

**NULL** — consistent with the staleness gate for a widely-discussed macro relationship at this short daily-change frequency.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
