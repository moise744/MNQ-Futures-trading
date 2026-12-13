# MNQ Closing Momentum → Next-Day Opening Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.191)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Does today's own RTH closing-30-minute momentum (15:30-16:00 ET) predict tomorrow's own RTH opening-30-minute continuation (09:30-10:00 ET)? Genuinely distinct from the already-tested same-day closing-window screen (v19.13, NULL, which correlated the pre-close move against the closing-window move within the same session) — this crosses the overnight boundary. Also distinct from the Liu & Tse overnight-return replication (v19.21, MARGINAL), which used the *full* overnight return, not the closing-30-minute momentum specifically.

**Mechanism, named loser, both tested equally**: INFORMED-POSITIONING/CONTINUATION (institutional closing-auction flow reflects genuine, still-unfolding conviction that continues into the next session) vs. EXHAUSTION/REVERSAL (a strong closing move reflects a short-term, low-liquidity closing-imbalance effect that naturally unwinds).

## 2. Construction

`scripts/mnq_closing_momentum_next_open_evidence_gathering.py`. RTH-only, pure OHLC. closing_mom = log(RTH close) − log(price at 15:30 ET); opening_mom (following day) = log(price at 10:00 ET) − log(RTH open); forward return signed onto the prior day's own closing-momentum direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 749 | +0.000161 | 0.287 | Continuation (ns) |
| Validation (2023-2025) | 742 | −0.000058 | 0.661 | Reversal (ns) |

Neither block approaches significance, and the sign flips entirely between blocks.

## 4. Classification

**NULL.** Closing-window momentum does not detectably carry over the overnight gap into the following day's own opening continuation.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
