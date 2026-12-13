# MNQ: Rejection Wick at the Session's Own Causal VWAP

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.113)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

A genuinely novel combination never tested in this program: a single-bar rejection wick specifically at the session's own causal VWAP, combining two components each already tested individually and found NULL in their own generic forms — VWAP as a reference level (only tested as an extreme-deviation construction, v22.25, NULL) and rejection-candle geometry (only tested with no specific reference level, v19.3, NULL). `scripts/mnq_vwap_rejection_wick_evidence_gathering.py`.

**Construction**: a bar's own low crosses below the causal VWAP but its own close recovers back above it (bullish rejection), or the mirror (bearish rejection); forward return signed onto the rejection's own implied (closing) direction. Standard dev 2020-2022/validation 2023-2025 split.

**Mechanism, named loser**: VWAP-anchored participants (VWAP-benchmarked execution algorithms, informed value-based buyers/sellers) defend the level — a brief intrabar breach that fails to hold plausibly reflects that defense. A no-effect/pure-noise account is tested equally, with both components' own individually-already-NULL precedent disclosed up front as a real reason to expect replication.

## 2. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 25,347 | not sig. | not sig. | not sig. |
| Validation | 26,476 | not sig. | not sig. | not sig. |

A decisively clean null on a very large sample (n≈25,000-26,000/block, among the largest in this program) — every point estimate is essentially zero (0.000000-0.000015), no cell close to significance, sign inconsistent between horizons and blocks.

## 3. Classification

**NULL** — replicates both individual components' own already-NULL results (v22.25, v19.3), a mutually-reinforcing triple-null. Combining two null constructions did not produce emergent signal here.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
