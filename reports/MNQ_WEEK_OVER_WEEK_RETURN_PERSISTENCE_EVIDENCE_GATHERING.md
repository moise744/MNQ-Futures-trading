# MNQ Week-Over-Week Return Persistence — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.241)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely fresh WEEKLY-timeframe return-persistence construction never tested in this program — distinct from every prior weekly-level construction (Monday-range breakout, v22.127, a LEVEL break, not a return; day-of-week, v19.12, tests Monday's OWN return, not the prior full week's; turn-of-month, v19.29; Friday close-unwind, v22.71/111, tests Mon-Thu cumulative trend predicting only Friday's own final hour, not the following week; the weekend-gap family, v22.43/46, the Friday-to-Monday gap, not a full week's own return). This is the direct weekly-timeframe analogue of the already-tested daily-streak-continuation screen (v22.137, NULL).

**Mechanism, named loser, both tested equally**: CONTINUATION (a full week's own realized direction reflects a genuine, still-unfolding institutional positioning shift that persists into the following week — the classic weekly-momentum account) vs. REVERSAL (a full week's own move reflects a temporary imbalance that mean-reverts once the following week's own flow normalizes).

## 2. Construction

`scripts/mnq_week_over_week_return_persistence_evidence_gathering.py`. RTH-only, pure OHLC. Each ISO calendar week's own full-session return (first RTH bar's own open of the week's first trading day, through the last RTH bar's own close of the week's last trading day); target = the immediately FOLLOWING week's own full-session return, signed onto the current week's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — sign-consistent, decisively not significant

| Block | n weeks | mean | p |
|---|---|---|---|
| Development | 156 | −0.002182 | 0.2540 (reversal, ns) |
| Validation | 157 | −0.000441 | 0.8907 (reversal, ns) |

Both blocks lean reversal, with no sign flip — but neither approaches significance, and validation is essentially flat. Consistent with this program's own repeated cross-cutting texture (v22.31) that MNQ's own directional constructions lean mean-reverting when they lean anywhere at all, even without individual significance.

## 4. Classification

**NULL.** No detectable week-over-week return relationship at this granularity.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
