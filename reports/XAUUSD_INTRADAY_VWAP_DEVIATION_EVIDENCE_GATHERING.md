# XAU/USD: Intraday VWAP Deviation — Reversion or Continuation?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.114)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Construction

Intraday VWAP deviation, the same construction already tested twice on MNQ (v22.25, NULL for extreme-decile deviation; v22.49/50, MARGINAL for the overnight-to-RTH-open version), never before tested on XAU/USD — no VWAP-based construction of any kind had been tried on this track before this screen. Built fresh per Part I §2/§22's own cross-asset-independence requirement. `scripts/xauusd_intraday_vwap_deviation_evidence_gathering.py`.

**A real bug caught and fixed before trusting any result**: a thin, single-print Sunday 17:00 ET reopen tick (std of one value = NaN, recurring weekly) poisoned every 20-day rolling window requiring zero NaNs, making the z-score entirely NaN. Fixed by dropping degenerate days from the trailing-std computation before rolling, so the window reflects 20 genuine trading days.

**Mechanism, named loser**: REVERSION account (VWAP-benchmarked execution flow leans against extreme deviations, pulling price back) vs. CONTINUATION account (a large deviation reflects a genuine, still-unfolding imbalance), both tested equally. NY-session-only; causal within-session cumulative VWAP; bar-level deviation z-scored against a causal trailing 20-day average of daily deviation-std; extreme-decile deviation defines the event; forward 5/10/15-minute return signed onto direction. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 81,540 | not sig. (reversion) | not sig. (continuation) | not sig. (continuation) |
| Validation | 83,592 | not sig. (reversion) | not sig. (reversion) | not sig. (reversion) |

A decisively clean null on a very large sample (n≈81,000-84,000/block, among the largest in this program) — no cell close to significance, sign inconsistent between horizons within development.

## 3. Classification

**NULL** — mirrors MNQ's own already-NULL result for the unconditioned extreme-VWAP-deviation construction (v22.25). No detectable unconditional directional tendency on either instrument tested so far.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
