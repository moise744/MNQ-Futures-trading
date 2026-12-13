# MNQ Open vs. Prior-Day VWAP — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.214)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Does the RTH open's own position relative to yesterday's own session VWAP (a continuously volume-weighted fair-value anchor) predict today's own full-session direction? Genuinely distinct reference level from prior close, prior high/low, and POC (a discrete bucket maximum) — VWAP is a continuously-weighted average across the entire day's own volume distribution.

**Mechanism, named loser, both tested equally**: CONTINUATION (opening above yesterday's own VWAP reflects genuine incremental buying interest, favoring further strength) vs. REVERSION (an open far from yesterday's own VWAP reflects an overnight overreaction that partially reverts).

## 2. Construction

`scripts/mnq_open_vs_prior_vwap_evidence_gathering.py`. Yesterday's own session VWAP (volume-weighted typical price); today's gap-from-VWAP causally normalized by a trailing 20-day average; full-session return signed onto the gap's own direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 754 | −0.000273 | 0.502 | Reversion (ns) |
| Validation (2023-2025) | 773 | −0.000408 | 0.284 | Reversion (ns) |

Both blocks lean the same direction (reversion toward prior VWAP), no sign flip, but neither approaches significance.

## 4. Classification

**NULL.** Does not clear this program's own bar for MARGINAL (no significant cell in either block).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
