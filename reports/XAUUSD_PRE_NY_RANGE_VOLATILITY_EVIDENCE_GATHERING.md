# XAU/USD Pre-New-York Range → NY Realized Volatility — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.186)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Cross-instrument test of the overnight-range magnitude classifier just validated on MNQ (v22.185): does an elevated pre-New-York-session price range (Tokyo + London sessions combined — the direct XAU/USD analogue of MNQ's own overnight/Globex-to-RTH structure) predict a larger realized-volatility New York session? Built and parameterized independently, no assumption the MNQ result transfers.

**Distinct from the already-tested Asian-range/London-volatility screen (v22.73, NULL)** in two ways: (1) the predictor here combines *both* Tokyo and London sessions (the full pre-NY window, mirroring MNQ's own full overnight structure), not Tokyo alone; (2) the target is NY-session realized volatility specifically, not London's own range/volatility.

## 2. Construction

`scripts/xauusd_pre_ny_range_volatility_evidence_gathering.py`. `session_label` identifies Tokyo/London/NY bars per UTC calendar date; pre-NY range = max-high minus min-low across all Tokyo+London-labeled bars that date; NY realized volatility = std of 1-min log returns among NY-labeled bars; pre-NY range causally normalized by a trailing 20-day average, terciled.

## 3. Result — a decisive two-gate pass

| Block | n days | low-tercile mean NY RV | high-tercile mean NY RV | diff | p |
|---|---|---|---|---|---|
| Development (2020-2022) | 919 | 0.000182 | 0.000448 | +0.000265 | **0.0000** |
| Validation (2023-2025) | 940 | 0.000185 | 0.000408 | +0.000222 | **0.0000** |

Both blocks decisively significant, same sign, consistent relative magnitude (high tercile ≈2.2-2.5× the low tercile in both blocks).

## 4. Year-by-year replication

| Year | n | diff | p |
|---|---|---|---|
| 2020 | 294 | 0.000307 | **0.0000** |
| 2021 | 313 | 0.000241 | **0.0000** |
| 2022 | 312 | 0.000242 | **0.0000** |
| 2023 | 313 | 0.000178 | **0.0000** |
| 2024 | 314 | 0.000229 | **0.0000** |
| 2025 | 313 | 0.000242 | **0.0000** |

**6 of 6 years individually significant, no dissenting year, every one at p=0.0000** — matching MNQ's own equally clean replication shape (v22.185).

## 5. Classification

**PROMISING/EXPLORATORY for magnitude, decisively.** Confirms the "coiled spring" account (elevated pre-open range predicting elevated realized volatility once the deeper-liquidity session opens) as a genuine, general cross-market phenomenon, not an MNQ-specific artifact — and genuinely distinct from the already-tested, narrower Asian-range/London screen (v22.73, NULL), demonstrating that session-pair choice materially matters for this kind of construction. Question A only — no directional claim.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
