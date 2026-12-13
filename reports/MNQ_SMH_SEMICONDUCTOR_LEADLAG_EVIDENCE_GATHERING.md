# MNQ: Semiconductor (SMH) Lead-Lag as a Direction Predictor

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.115)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

A genuinely fresh cross-asset construction never tested under this active program: SMH (semiconductor-sector ETF, already owned) as a leading indicator for MNQ — distinct from the already-tested QQQE breadth-divergence screen (v22.112, NULL, internal cap-weight vs. equal-weight concentration), this tests a specific, well-known sector known for cyclicality and heavy NDX weight. `scripts/mnq_smh_semiconductor_leadlag_evidence_gathering.py`.

**Disclosed coverage limitation**: SMH data covers only 2020-2023 — a narrower within-window split is used (dev 2020-2021, validation 2022-2023), matching the already-established VIX9D precedent (v20.12).

**Mechanism, named loser**: LEAD-LAG account — semis, being highly cyclical, may lead broader Nasdaq-100 sentiment by a few days, tested against a no-relationship/already-priced-in account.

Predictor: causal trailing 5-day relative-strength spread (cumulative SMH log-return minus cumulative MNQ log-return). Target: MNQ's own forward 1/3/5-trading-day return, signed onto the spread's own direction.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev (2020-2021) | not sig. (contradicts) | not sig. (confirms) | not sig. (contradicts) |
| Validation (2022-2023) | not sig. (confirms) | not sig. (confirms) | not sig. (confirms) |

No cell significant anywhere; development's own sign is internally inconsistent across horizons.

## 3. Classification

**NULL** — no detectable semiconductor lead-lag relationship with MNQ's own forward return at this construction and these horizons, within the disclosed coverage window available.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
