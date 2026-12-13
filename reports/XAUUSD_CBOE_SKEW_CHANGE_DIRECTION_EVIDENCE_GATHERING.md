# XAU/USD: CBOE SKEW Index Day-over-Day Change as a Safe-Haven-Flow Predictor

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.108)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Construction

The CBOE SKEW index change construction just tested on MNQ (v22.107, NULL), applied to XAU/USD directly — built fresh, not assumed to transfer, per Part I §2/§22's own cross-asset-independence requirement. `scripts/xauusd_cboe_skew_change_direction_evidence_gathering.py`.

**Mechanism, named loser, distinct from MNQ's own account**: SAFE-HAVEN FLOW — a rising SKEW (growing equity-tail-risk/crash-hedging demand) plausibly coincides with or precedes flight-to-safety flow into gold, a genuinely different causal story from MNQ's own equity-specific discount-rate account. A NULL/NOISE account (per MNQ's own already-tested result) tested with equal seriousness.

Predictor: SKEW's own 1-business-day-lagged day-over-day change. Target: XAU/USD's own forward 1/3/5-trading-day NY-session close-to-close return, signed onto the change's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev | not sig. (confirms) | not sig. (contradicts) | not sig. (confirms) |
| Validation | not sig. (confirms) | not sig. (confirms) | not sig. (confirms) |

No cell significant anywhere. 5 of 6 cells lean confirming the safe-haven account (only dev 3d dissents), a mild sign consistency, but no cell approaches significance in either block — a weak, non-significant lean, not a real development effect worth further scrutiny.

## 3. Classification

**NULL** — a genuinely different mechanism from MNQ's own (safe-haven flow vs. discount-rate/equity valuation), independently tested and independently null. Closes out this data source as a direct XAU/USD predictor.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
