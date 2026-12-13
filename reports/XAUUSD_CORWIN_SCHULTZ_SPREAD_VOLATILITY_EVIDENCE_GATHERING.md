# XAU/USD Corwin-Schultz Spread Magnitude Classifier — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.294)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **PROMISING/EXPLORATORY for magnitude, decisively — a clean cross-instrument replication.**

## 1. Motivation

The Corwin & Schultz (2012) OHLC-only high-low spread estimator just decisively validated on MNQ (v22.294, PROMISING/EXPLORATORY), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, no assumption of transfer.

## 2. Construction

`scripts/xauusd_corwin_schultz_spread_volatility_evidence_gathering.py`. NY-session-only, pure OHLC. Identical 2-period Corwin-Schultz formula, computed per-day, strictly causal. Terciled within each block; target = forward realized volatility at 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive two-gate pass

| Block | Horizon | high_mean | low_mean | diff | p |
|---|---|---|---|---|---|
| Development | 5m | 0.000313 | 0.000187 | +0.000126 | **0.0000 (SIG)** |
| Development | 10m | 0.000324 | 0.000201 | +0.000123 | **0.0000 (SIG)** |
| Development | 15m | 0.000325 | 0.000210 | +0.000116 | **0.0000 (SIG)** |
| Validation | 5m | 0.000279 | 0.000171 | +0.000107 | **0.0000 (SIG)** |
| Validation | 10m | 0.000290 | 0.000184 | +0.000106 | **0.0000 (SIG)** |
| Validation | 15m | 0.000294 | 0.000192 | +0.000102 | **0.0000 (SIG)** |

Both blocks decisively significant at all 3 horizons, on very large samples (n≈168,000-266,000 per tercile per block, n≈505,000 bars total per block) — a clean cross-instrument replication of the MNQ finding.

## 4. Classification

**PROMISING/EXPLORATORY for magnitude, decisively** — confirms the Corwin-Schultz estimator as a genuine cross-market phenomenon on both instruments this program covers, matching Roll's own estimator's cross-instrument replication (v22.291). Question A only, no directional claim.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
