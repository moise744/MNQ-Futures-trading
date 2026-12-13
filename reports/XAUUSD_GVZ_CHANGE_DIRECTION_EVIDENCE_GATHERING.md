# XAU/USD GVZ (Gold VIX) Change Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.247)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely fresh, already-owned options/volatility-surface data source never before tested as a direct directional predictor under the current program: the CBOE Gold Volatility Index (GVZ, FRED GVZCLS), gold's own direct implied-volatility gauge. Full 2008-2026 coverage, no gap. Named generically in RESEARCH_RULES.md's own data-source list as an owned series but never appears as its own dedicated hypothesis screen in this program's own revision log. Distinct from every other volatility-surface series already tested on XAU/USD.

**Mechanism, named loser, both tested equally**: RISING GVZ reflects rising options-hedging demand/fear specifically in gold, plausibly coinciding with a strengthening safe-haven bid (the classic "fear index" account, already used for VIX on MNQ) vs. a CONTRARIAN/already-priced-in account (the staleness gate's own expectation).

## 2. Construction

`scripts/xauusd_gvz_change_direction_evidence_gathering.py`. Reuses the already-verified DFII10/HY-credit-spread screens' own lag/reindex/signed-correlation pattern verbatim. GVZCLS's own day-over-day change, using a 1-business-day-lagged value; XAU/USD's own forward 1/3/5-trading-day NY-session close-to-close return, signed onto the GVZ change's own direction.

## 3. Result — a decisive null

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1d | 931 | +0.000073 | 0.8833 |
| Development | 3d | 931 | −0.000023 | 0.8753 |
| Development | 5d | 931 | −0.000080 | 0.8260 |
| Validation | 1d | 935 | −0.000004 | 0.9007 |
| Validation | 3d | 933 | +0.000313 | 0.6680 |
| Validation | 5d | 931 | +0.000291 | 0.7653 |

No cell approaches significance anywhere (all p > 0.66); the sign is inconsistent both within and between blocks — decisively no detectable relationship, not merely an underpowered one (n≈930/cell).

## 4. Classification

**NULL.** Consistent with the staleness-gate expectation for a professionally, continuously monitored implied-volatility gauge.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
