# XAU/USD Roll-Implied-Spread Magnitude Classifier — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.290)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **PROMISING/EXPLORATORY for magnitude, decisively — a clean cross-instrument replication of the MNQ finding.**

## 1. Motivation

Roll's (1984) OHLC-only implied-spread magnitude classifier just decisively validated on MNQ (v22.290, PROMISING/EXPLORATORY, 6/6-year replication), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, no assumption of transfer.

**Mechanism (Question A/magnitude only)**: identical to the MNQ version — an elevated Roll-implied spread reflects a genuinely less liquid, more uncertain environment, plausibly predicting larger forward realized volatility.

## 2. Construction

`scripts/xauusd_roll_implied_spread_volatility_evidence_gathering.py`. NY-session-only, pure OHLC. Trailing 20-bar rolling covariance of consecutive price changes, per-day, shifted by one bar (no lookahead); Roll spread terciled within each block; forward realized volatility at 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive two-gate pass

| Block | Horizon | high_mean | low_mean | diff | p |
|---|---|---|---|---|---|
| Development | 5m | 0.000319 | 0.000185 | +0.000134 | **0.0000 (SIG)** |
| Development | 10m | 0.000327 | 0.000197 | +0.000130 | **0.0000 (SIG)** |
| Development | 15m | 0.000329 | 0.000203 | +0.000125 | **0.0000 (SIG)** |
| Validation | 5m | 0.000285 | 0.000170 | +0.000115 | **0.0000 (SIG)** |
| Validation | 10m | 0.000291 | 0.000183 | +0.000108 | **0.0000 (SIG)** |
| Validation | 15m | 0.000292 | 0.000190 | +0.000102 | **0.0000 (SIG)** |

Both blocks decisively significant at all 3 horizons, on very large samples (n≈163,000-244,000 per tercile per block, n≈488,000 bars total per block) — a clean cross-instrument replication of the MNQ finding.

## 4. Classification

**PROMISING/EXPLORATORY for magnitude, decisively** — confirms Roll's implied-spread estimator as a genuine cross-market phenomenon on both instruments this program covers, not an MNQ-specific artifact. Question A only, no directional claim.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
