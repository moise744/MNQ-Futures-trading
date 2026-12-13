# MNQ Range-Expansion Streak — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.265)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely novel construction never tested in this program: a "range-expansion streak" — N consecutive 1-minute bars each with a strictly LARGER range (high−low) than the immediately preceding bar, regardless of each bar's own individual direction — a "volatility acceleration" pattern, distinct from every prior streak construction (all of which require same-direction closes or non-overlapping bodies, never a monotonic range-magnitude condition irrespective of direction). Also distinct from the already-tested "conviction bar" (single-bar size + close-location) and "body-gap run" (body location/overlap) — this is the first construction to require multiple consecutive bars each escalating in raw range.

**Causal design**, learned directly from the SMBR1/single-bar-absorption lessons: fires the first time a run reaches exactly 4 consecutive range-escalating bars, using only that bar and prior bars.

**Mechanism, named loser, both tested equally**: CONTINUATION (a genuinely escalating range reflects urgency building bar over bar, still-unfolding) vs. REVERSAL (an accelerating range is a classic capitulation/climax signature, the move exhausts precisely because it escalated too quickly). Direction is defined as the sign of the window's own net price change.

## 2. Construction

`scripts/mnq_range_expansion_streak_evidence_gathering.py`. RTH-only, pure OHLC. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a clean, decisive null in both blocks

| Block | Horizon | n | CONTINUATION mean | p |
|---|---|---|---|---|
| Development | 5m | 1,716 | −0.000005 | 0.9793 |
| Development | 10m | 1,716 | +0.000033 | 0.4673 |
| Development | 15m | 1,716 | −0.000021 | 0.7860 |
| Validation | 5m | 1,564 | −0.000004 | 0.9013 |
| Validation | 10m | 1,563 | −0.000046 | 0.1733 |
| Validation | 15m | 1,562 | −0.000040 | 0.3793 |

No cell approaches significance in either block; point estimates are negligible throughout.

## 4. Classification

**NULL.**

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
