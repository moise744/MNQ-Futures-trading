# MNQ: CBOE SKEW Index Day-over-Day Change as a Direct Direction Predictor

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.107)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

A genuinely fresh options/volatility-surface variable never tested in this program: the CBOE SKEW index's own day-over-day change (`data/skew/skew_daily_2020_2025.csv`, already owned, full 2020-2025 coverage). SKEW measures the relative price of deep out-of-the-money S&P 500 puts vs. at-the-money options (perceived tail/crash-hedging demand) — distinct from every other options series already tested (VIX/VXN level and term structure, GEX, DIX, VIX-futures positioning). `scripts/mnq_cboe_skew_change_direction_evidence_gathering.py`.

**Mechanism, named loser, both tested with equal seriousness**: (1) INFORMATION account — rising SKEW reflects genuine, growing tail-risk hedging demand, predicting continued weakness; (2) NULL/NOISE account — SKEW is empirically well-documented to spike around one-off event-driven hedging that reverts without predicting anything, a widely-discussed reason to expect no reliable signal at this frequency.

Predictor: SKEW's own 1-business-day-lagged day-over-day change. Target: MNQ's own forward 1/3/5-trading-day RTH close-to-close return, signed onto the change's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev | not sig. (contradicts) | not sig. (contradicts) | not sig. (contradicts) |
| Validation | not sig. (confirms) | not sig. (confirms) | not sig. (confirms) |

No cell significant anywhere; the sign itself flips entirely between blocks (dev leans contradicting the information account at all 3 horizons, validation leans confirming it at all 3 horizons) — not a fade of a real effect, a genuinely inconsistent near-zero relationship.

## 3. Classification

**NULL** — consistent with the pre-registered "SKEW is largely noise at daily frequency" expectation. Closes out this data source as a direct MNQ direction predictor.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
