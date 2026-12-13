# XAU/USD: Gold Futures Open-Interest Change → Forward Volatility — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.171)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Genuinely distinct from the just-closed net-positioning direction tests (v22.169 Managed Money, v22.170 Commercial, both NULL): this is about *participation/liquidity level*, not directional conviction, and it is a Question A (magnitude) claim — mirroring the already-decisively-validated "activity clustering / near-critical" account (v22.1, v22.148) but using a weekly, futures-positioning-based participation-surge proxy instead of an intraday tick/volume Fano factor.

**Mechanism, named loser**: a large week-over-week open-interest surge reflects genuine new capital/participants entering positions — plausibly still-unresolved price discovery, predicting elevated forward realized volatility as those positions are actively managed/hedged/unwound. A no-relationship account (OI change reflecting stable rollover activity) tested equally.

## 2. Construction

`scripts/xauusd_gold_oi_change_volatility_evidence_gathering.py`. Reuses the already-extended gold COT data (`load_gold_cot`, both files concatenated 2010-2025) and the v22.169 publish-lag pattern. New: causal week-over-week |% change| in `Open_Interest_All` vs. forward 5-trading-day realized volatility (std of daily log returns, XAU/USD NY-session close).

## 3. Result

| Block | n | r | p |
|---|---|---|---|
| Development (2020-2022) | 156 | +0.1403 | 0.0806 |
| Validation (2023-2025) | 155 | +0.0401 | 0.6205 |

Sign-consistent (both confirm the mechanism), development is a real near-miss but does not itself clear significance; validation fades further.

## 4. Classification

**NULL.** Development never clears p<0.05, so per this program's own established practice no year-by-year replication check is triggered. Question A (magnitude) only throughout — no directional claim made or implied.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
