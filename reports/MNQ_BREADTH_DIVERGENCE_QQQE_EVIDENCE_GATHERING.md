# MNQ: Market Breadth Divergence (Cap-Weighted vs. Equal-Weight NASDAQ-100, via QQQE)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.112)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

A genuinely fresh cross-asset construction never tested in this program: QQQE (the equal-weight NASDAQ-100 ETF, already owned, `data/qqqe/qqqe_daily_full_history.csv`, full 2012-2026 coverage) against MNQ's own cap-weighted NDX-tracking return. Distinct from the already-tested MNQ-vs-SPX relative-strength screen (v22.44, NULL, which compared NDX to the broad market) — this isolates INTERNAL breadth/concentration (mega-cap leadership) within the Nasdaq-100 itself. `scripts/mnq_breadth_divergence_qqqe_evidence_gathering.py`.

**Mechanism, named loser**: "narrow breadth" account — persistent cap-weighted outperformance over equal-weight (a handful of mega-caps driving the index) is widely cited by market commentators as a fragility/concentration-risk warning, predicting eventual mean-reversion (REVERSAL). A MOMENTUM/QUALITY account holds this reflects genuine, still-unfolding earnings differentiation that continues. Both tested equally — exactly the kind of well-known market-commentary relationship the staleness gate expects to be either priced in or pure narrative.

Predictor: causal trailing 5-day breadth spread (cumulative MNQ log-return minus cumulative QQQE log-return). Target: MNQ's own forward 1/3/5-trading-day return, signed onto the spread's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev | not sig., reversal-leaning | not sig., momentum-leaning | not sig., momentum-leaning |
| Validation | not sig., reversal-leaning | not sig., momentum-leaning | not sig., momentum-leaning |

No cell significant anywhere. A mildly interesting, explicitly non-escalated texture: the sign is consistent WITHIN each horizon ACROSS both blocks (1-day leans reversal in both blocks, 3-day and 5-day lean momentum in both blocks) — but the magnitude never approaches significance at any horizon, so per Part I §12 this is disclosed honestly and not chased further.

## 3. Classification

**NULL** — no significant cell at any horizon in either block. The narrow-breadth commentary account shows no detectable, tradable relationship with MNQ's own forward return at this construction and these horizons.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
