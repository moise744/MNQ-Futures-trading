# MNQ Prior-Close-vs-VWAP → Next-Day Return — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.357+)
**Status:** Track B, a seventeenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for REVERSION.**

## 1. Motivation

Tests whether YESTERDAY's own RTH session closed above or below its own session VWAP — a cross-day application, genuinely distinct from every same-day VWAP screen already tested (intraday VWAP deviation v22.25/49-50, VWAP rejection wick v22.113, VWAP band absorption v22.244, VWAP slope v22.338, first VWAP cross v22.342, VWAP-TWAP spread v22.284 — all test the same-day reaction, never whether yesterday's own closing position relative to its own VWAP predicts today).

**CONTINUATION account:** closing above/below the session's own volume-weighted average reflects genuine, still-unresolved pressure, likely to carry forward. **REVERSION account:** closing away from VWAP means late participants paid a premium/discount that mean-reverts once the next session's own deeper liquidity reasserts fair value. Both tested equally.

## 2. Construction

`scripts/mnq_prior_close_vs_vwap_next_day_evidence_gathering.py`. RTH-only, OHLC+volume. Causal within-day cumulative VWAP; prior_close_vs_vwap = sign(prior day's own RTH close − prior day's own final VWAP); forward return = today's own full RTH-session return (open to close). One observation per trading day, block-bootstrap block_size=5.

## 3. Result

| Block | CONTINUATION | REVERSION |
|---|---|---|
| Dev (n=774) | **SIG NEGATIVE** (p=0.0107) | mirror image, SIG POSITIVE |
| Validation (n=773) | ns, same (reversion-favoring) sign throughout | mirror image |

Development decisively favors REVERSION. Validation fades to non-significance but stays correctly signed (a fade, not a flip).

## 4. Classification

**MARGINAL for REVERSION** — a real, development-block effect that does not survive validation, the program's own well-established "real dev effect, fades in validation" shape. Consistent with the program's own recurring cross-cutting texture (v22.31) that MNQ's own directional constructions lean mean-reverting whenever they lean anywhere at all.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
