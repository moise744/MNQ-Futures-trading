# MNQ Gap-Streak Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.221)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A fresh GAP-STREAK construction — consecutive same-direction overnight gaps (RTH open vs. the prior RTH close), genuinely distinct from both the already-tested daily open-to-close streak (v19.2/v22.76-82) and the single-gap-fill screen (v22.26/43/46). Does a run of gaps in the same direction predict the next gap's own direction?

**Mechanism, named loser, both tested equally**: CONTINUATION (repeated same-direction gaps reflect a persistent, still-unfolding source of one-sided overnight positioning) vs. EXHAUSTION (a run of same-direction gaps consumes the available one-sided overnight flow, favoring reversal).

## 2. Construction

`scripts/mnq_gap_streak_persistence_evidence_gathering.py`. gap = today's RTH open minus yesterday's own RTH close; a streak = 3+ consecutive same-signed gaps ending today; forward target = the following day's own gap, signed onto the streak's own direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 185 | −10.43 | 0.1360 | Reversal (ns) |
| Validation (2023-2025) | 223 | +11.00 | 0.2367 | Continuation (ns) |

The sign flips entirely between blocks; neither approaches significance.

## 4. Classification

**NULL.** Does not clear this program's own bar for MARGINAL (no significant cell in either block, and the sign is inconsistent between blocks).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
