# MNQ — DIX (Dark-Pool Buying Pressure) → Forward Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+options` (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_dix_dark_pool_direction_evidence_gathering.py`

## 1. Motivation

Tests SqueezeMetrics' own DIX (Dark Index) as a primary directional predictor — genuinely distinct in mechanism and construction from the GEX-regime screen (v20.3, NULL): GEX measures dealer gamma exposure (a hedging-flow/volatility mechanism), DIX measures the fraction of consolidated-tape volume executed in dark pools classified as buyer-initiated — a buying-*pressure* mechanism. SqueezeMetrics' own published claim is that elevated DIX reflects "smart money" accumulation off-exchange, preceding broad-market strength — tested fresh on MNQ's own price action per Part II §II.11 (never assumed to transfer from SPX, which is what the DIX series is actually computed on).

**Mechanism / named loser (Part II §II.6):** if DIX genuinely captures informed institutional buying pressure executed away from the visible order book, elevated DIX should predict subsequent upward drift — participants selling into dark-pool-informed accumulation are the structurally losing side. Both continuation of the claimed relationship and its opposite (contrarian) tested, neither assumed.

**Disclosed limitation:** DIX is computed on S&P 500 dark-pool volume, not Nasdaq-100/MNQ-specific volume — used as a broad-market proxy (SPX and Nasdaq-100 are highly correlated, overlapping large-cap universes), not a literal MNQ-specific measure.

## 2. Construction

Prior trading day's DIX value (strictly causal, `prior_value` reused), z-scored against a trailing 60-day window, tested against forward 1/3/5-trading-day log-returns. Block-bootstrap correlation. Standard dev 2020–2022 / validation 2023–2025 split (DIX data covers 2011–2026, no coverage limitation).

## 3. Results

| Block | Horizon | n | r | Direction | p |
|---|---|---|---|---|---|
| Dev | 1d | 716 | +0.0315 | bullish | 0.3507 |
| Dev | 3d | 716 | +0.0825 | bullish | 0.0953 |
| Dev | 5d | 716 | +0.0734 | bullish | 0.1960 |
| Validation | 1d | 772 | -0.0512 | bearish/contrarian | 0.2127 |
| Validation | 3d | 770 | -0.0436 | bearish/contrarian | 0.3527 |
| Validation | 5d | 768 | -0.0159 | bearish/contrarian | 0.7393 |

## 4. Interpretation

No cell reaches significance. The development block's 3-day horizon is the closest thing to a near-miss (p=0.0953, bullish, matching SqueezeMetrics' own claim), but the entire sign flips to bearish at all three horizons in validation — a clean, complete reversal, not merely a fade.

**Classification: NULL.** Consistent with this session's broader pattern (dev-only near-miss, full sign flip in validation). Not escalated.

## 5. Session status

This closes the DIX candidate and, with it, the readily available SqueezeMetrics GEX/DIX series (both now tested as primary direction predictors: GEX-regime v20.3 NULL, DIX v20.5). Combined with the COT positioning screen (v20.4) and the two MBO screens (v20.1/v20.2), five distinct OHLC+MBO/options combinations have now been tested this cycle. Remaining candidates not yet tried: VIX9D term structure, VIX-futures leveraged-fund positioning (`data/cftc_cot/vix_futures_leveraged_weekly.csv`).
