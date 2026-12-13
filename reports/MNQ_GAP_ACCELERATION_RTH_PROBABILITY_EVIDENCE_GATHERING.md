# MNQ Gap Acceleration — RTH Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.391)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism.

## 1. Motivation

A genuinely fresh OHLC-derived condition: whether today's own overnight gap magnitude is ACCELERATING (larger than yesterday's own gap) or DECELERATING (smaller) — distinct from every prior gap construction (gap-fill sign persistence v22.26/43 MARGINAL, gap-streak sign persistence v22.221 NULL, gap-magnitude conditioning of fill tendency v22.123 NULL — none test the rate of change in consecutive gap sizes as its own state).

## 2. Construction

Reuses `build_daily_gaps()` from v22.26 verbatim; `accelerating` = |today's gap| > |yesterday's gap| (fully causal, both known before today's RTH session begins); target = sign of RTH open-to-close return. CONTINUATION (accelerating gap = intensifying momentum) vs. REVERSAL (decelerating gap = move petering out) tested with equal seriousness. Primary output: P(RTH direction matches gap direction) vs. null 0.5, split by ACCELERATING/DECELERATING.

**Engineering note**: a real bug caught and fixed before trusting any result — `build_daily_gaps()`'s own index is composed of raw `datetime.date` objects, not `pd.Timestamp`, raising a comparison error on block-slicing; fixed by normalizing via `pd.to_datetime()` before use (the same class of bug already documented in v22.343).

## 3. Result — a genuine block-level sign reversal

| Block | Gap regime | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|---|
| Dev | ACCELERATING | 394 | **0.579** | **0.0067** | +0.000939 | 0.1127 |
| Dev | DECELERATING | 378 | 0.508 | 0.7180 | −0.000227 | 0.7227 |
| Val | ACCELERATING | 393 | 0.450 | 0.0573 (near-miss) | −0.000872 | **0.0413** |
| Val | DECELERATING | 380 | 0.521 | 0.4700 | −0.000131 | 0.8380 |

Development's ACCELERATING-gap cell shows a real, significant CONTINUATION probability edge. Validation's ACCELERATING-gap cell shows the OPPOSITE — a near-miss reversal probability plus a significantly negative mean return (i.e., a real reversal tendency, not merely a fade of development's finding). This is a genuine sign flip, not a decay.

**Year-by-year (ACCELERATING gap's own P(continuation)):**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 123 | 0.593 | **0.0440** |
| 2021 | 134 | 0.530 | 0.5553 |
| 2022 | 137 | 0.613 | **0.0113** |
| 2023 | 131 | 0.458 | 0.2427 |
| 2024 | 130 | 0.477 | 0.5433 |
| 2025 | 132 | 0.417 | 0.0927 |

**All three development years (2020-2022) lean continuation (2 of 3 individually significant); all three validation years (2023-2025) lean the opposite direction (reversal, none individually significant but consistently so).** A clean sign split exactly at the dev/validation boundary — the same "block-level sign reversal" shape already documented multiple times in this program (e.g. v22.252, v22.262).

## 4. Classification

**NULL, for genuine sign instability.** A massively significant per-block relationship (development) that reverses direction in validation is evidence of regime instability, not a real, reproducible tendency — matching the established v19.20 precedent for this exact shape.

## 5. Interpretation

The DECELERATING-gap subset shows no detectable tendency in either block, roughly consistent with a genuine contrast case. The ACCELERATING-gap subset's own instability is a genuinely informative negative result: whatever relationship, if any, exists between consecutive gap-size acceleration and RTH direction is not stable across this sample's own two multi-year regimes.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
