# XAU/USD Week-Over-Week Return Persistence — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.242)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

The week-over-week return-persistence construction just tested on MNQ (v22.242, NULL) applied fresh to XAU/USD — built and parameterized independently, no assumption the MNQ result transfers (Part I §2/§22's own cross-asset-independence requirement). NY-session-only, matching this track's own established weekly-construction convention (v22.71 Friday close-unwind).

**Mechanism, named loser, both tested equally**: CONTINUATION (a full week's own realized direction reflects a genuine, still-unfolding positioning shift persisting into the following week) vs. REVERSAL (a full week's own move mean-reverts once the following week's own flow normalizes).

## 2. Construction

`scripts/xauusd_week_over_week_return_persistence_evidence_gathering.py`. NY-session-only. Each week's own full return (Monday's own NY-session open through Friday's own NY-session close); target = the immediately FOLLOWING week's own full NY-session return, signed onto the current week's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine sign flip between blocks

| Block | n weeks | mean | p |
|---|---|---|---|
| Development | 157 | −0.000888 | 0.5453 (reversal, ns) |
| Validation | 156 | +0.002086 | 0.1140 (continuation, ns, near-miss) |

The sign flips entirely between blocks — development leans reversal, validation leans continuation (the closer near-miss of the two, but with no supporting development signal in the same direction). Neither block approaches significance.

## 4. Classification

**NULL.** Does not replicate MNQ's own already-NULL result for the same construction in either sign or significance — two independently-earned nulls for the same idea on two different instruments.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
