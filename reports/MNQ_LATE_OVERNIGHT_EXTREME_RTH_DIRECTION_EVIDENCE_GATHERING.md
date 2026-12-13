# MNQ Late Overnight Extreme → RTH Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.218)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A fresh application of the "late extreme" idea (already tested at daily resolution — which of today's own RTH high/low came later, predicting tomorrow's direction, v22.51, NULL) to the overnight-to-RTH transition specifically: within the overnight (Globex) session immediately preceding today's own RTH open, did the session's own high or its own low occur later (closer to the RTH open)? Genuinely distinct window and transition from v22.51.

**Mechanism, named loser, both tested equally**: CONTINUATION (a late-forming overnight extreme reflects genuine, still-building directional pressure heading into the RTH open) vs. EXHAUSTION (a late-forming extreme in the illiquid overnight session reflects a thin-liquidity, unsustainable push that reverses once RTH participation resumes).

## 2. Construction

`scripts/mnq_late_overnight_extreme_rth_direction_evidence_gathering.py`. Overnight window = today's RTH open (09:30 ET) back to yesterday's own RTH close (16:00 ET), reusing the already-validated overnight-range window construction (v22.184) but tracking WHEN the extreme occurred, not merely its own range. Direction = +1 if the overnight high occurred later than the low, −1 otherwise. Forward target = today's own full RTH-session return, signed onto that direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 773 | +0.000133 | 0.7233 | Continuation (ns) |
| Validation (2023-2025) | 773 | −0.000211 | 0.5547 | Exhaustion (ns) |

The sign flips entirely between blocks; neither approaches significance.

## 4. Classification

**NULL.** Does not clear this program's own bar for MARGINAL (no significant cell in either block, and the sign is inconsistent between blocks).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
