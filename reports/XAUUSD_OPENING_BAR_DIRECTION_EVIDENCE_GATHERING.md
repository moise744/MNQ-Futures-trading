# XAU/USD Opening-Bar Direction (London Session) — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.256)
**Status:** Track B (owner-directed, standing fully autonomous "continue and never stop until you find something" instruction, 2026-09-09). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

The MNQ opening-bar-direction construction just tested (v22.256, MARGINAL: real dev effect that fades in validation) applied fresh to XAU/USD — built and parameterized independently, no assumption of transfer. Uses the London-session open specifically, gold's own historical primary trading hub.

**Mechanism, named loser, same as the MNQ version**: CONTINUATION (the first minute reflects the immediate resolution of overnight order imbalance meeting the session's own deepest liquidity for the first time) vs. REVERSAL (the very first print is disproportionately driven by stop-running/order-imbalance noise specific to the open).

## 2. Construction

`scripts/xauusd_opening_bar_direction_evidence_gathering.py`. London-session-only. Direction = sign(close−open) of the first London-session bar each day; target = the remainder-of-London-session return, signed onto that direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive null

| Block | n | mean_signed_ret | p |
|---|---|---|---|
| Development | 772 (406 up-open, 366 down-open) | +0.000005 | 0.8873 |
| Validation | 770 (349 up-open, 421 down-open) | +0.000009 | 0.8973 |

Both blocks essentially zero effect — no sign flip, but the magnitude is negligible in both blocks, not merely non-significant. Does not replicate MNQ's own MARGINAL finding for the same construction.

## 4. Classification

**NULL.**

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
