# MNQ Harami Pattern — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.347+)
**Status:** Track B, a tenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **NULL, decisively.**

## 1. Motivation

Tests the classical 2-bar "Harami" candlestick pattern — a large-bodied bar followed by a bar whose own BODY is entirely contained within the first bar's own BODY (not its full range) — genuinely distinct from the already-tested inside bar (v19.24, NULL, which requires containment of the full high-low RANGE, a materially looser condition) and from every Doji construction (which defines "small" relative to the bar's own range, not relative to a prior bar's body).

**REVERSAL account** (the classical reading): a large directional bar reflects one-sided conviction, and the following bar's own inability to extend beyond that body signals the losing side has already begun to reassert two-sided interest. **CONTINUATION account:** staleness gate — a decades-old pattern; if priced in, the "pause" is mere consolidation before bar 1's own trend resumes. Both tested equally.

## 2. Construction

`scripts/mnq_harami_pattern_evidence_gathering.py`. RTH-only, pure OHLC. "Large body" (bar 1) = at least 1.5× a causal trailing-20-day average 1-minute body size (shifted one day). Fires at bar 2's own close, the first bar whose own body is entirely contained within bar 1's own body — fully causal.

## 3. Result

| Block | REVERSAL | CONTINUATION |
|---|---|---|
| Dev (n=17,319) | ns at all 3, negligible magnitude (\|mean\|≤0.000014) | mirror image |
| Validation (n=18,767) | ns at all 3, negligible magnitude (\|mean\|≤0.000022) | mirror image |

No cell approaches significance in either block on a very large, well-powered sample.

## 4. Classification

**NULL, decisively** — consistent with the staleness gate for a decades-old, widely-taught classical pattern.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
