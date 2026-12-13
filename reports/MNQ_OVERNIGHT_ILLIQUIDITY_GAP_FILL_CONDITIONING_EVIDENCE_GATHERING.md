# MNQ Overnight Illiquidity × Gap-Fill Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.295)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the discrimination hypothesis — contradicted in the one cell that clears significance.**

## 1. Motivation

A genuinely fresh combination of the overnight RTH-to-RTH gap-fill screen (v22.26/43, MARGINAL) conditioned on a new measure: the OVERNIGHT SESSION's own Roll-implied illiquidity (the same estimator just decisively validated intraday, v22.290-291, applied here as a single aggregate value over the full overnight Globex window). Distinct from every prior gap-conditioning attempt (gap magnitude, v22.123, NULL; gap efficiency, v22.187/200, NULL/MARGINAL).

**Mechanism, both tested equally**: HIGH-illiquidity (an overnight move in a thin, wide-implied-spread market is more likely a stale artifact — should fill MORE) vs. LOW-illiquidity (a move in a comparatively liquid market more plausibly reflects genuine information — should fill LESS, or extend).

## 2. Construction

`scripts/mnq_overnight_illiquidity_gap_fill_conditioning_evidence_gathering.py`. Reuses `build_daily_gaps` from v22.26 verbatim. Overnight Roll-spread = a single aggregate estimate per night (negative serial covariance of the overnight window's own consecutive price changes, same formula as v22.290, computed once per night). Gap days split into within-block terciles; forward return from the RTH open signed onto gap direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Subset | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | HIGH-illiquidity | 258 | p=0.2393 | p=0.2813 | p=0.7020 |
| Development | LOW-illiquidity | 349 | **p=0.0107 (SIG, fill)** | p=0.2493 | p=0.1593 |
| Validation | HIGH-illiquidity | 258 | p=0.8333 | p=0.8700 | p=0.6980 |
| Validation | LOW-illiquidity | 313 | p=0.8800 | p=0.9973 | p=0.1920 |

Only one cell clears significance (development, LOW-illiquidity, 5m) — and it is the LOW-illiquidity subset, not the predicted HIGH-illiquidity subset, that shows the reversion effect. The HIGH-illiquidity subset shows nothing in either block. Validation shows nothing anywhere.

## 4. Classification

**NULL for the discrimination hypothesis** — contradicted in the one cell that clears significance (the wrong subset), not merely unconfirmed. Does not alter v22.26's own MARGINAL classification for the underlying unconditioned gap-fill tendency, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
