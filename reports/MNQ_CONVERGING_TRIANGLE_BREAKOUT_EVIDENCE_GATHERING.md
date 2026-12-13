# MNQ Converging Triangle (Symmetrical Wedge) Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.178)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

The classical converging-triangle/symmetrical-wedge chart pattern (successive swing highs decreasing while successive swing lows increase — a compressing range) and its own breakout direction. Genuinely distinct from every already-tested swing-point construction (structural break/reclaim, Fibonacci retracement, level-age conditioning) — none of which required a genuine two-sided convergence of *both* boundaries at once, the defining feature of this classical pattern.

**Mechanism, named loser, both tested equally**: COMPRESSION-RELEASE/BREAKOUT-CONTINUATION (a genuinely converging range reflects a real supply/demand equilibrium narrowing toward resolution — the classical technical-analysis prediction) vs. FALSE-BREAKOUT/FAKE-OUT (a converging, thinning range reflects vanishing genuine two-sided interest, making a "breakout" more likely a stop-hunt on the last remaining thin liquidity that reverts).

## 2. Construction

`scripts/mnq_converging_triangle_breakout_evidence_gathering.py`. Reuses the identical fractal-confirmed K=3 swing-point detection from the already-tested swing-structure-break screen (v19.6) verbatim, but tracks the two most recently confirmed swing highs and lows as ordered sequences. A converging-triangle event fires when the last two confirmed swing highs are strictly decreasing AND the last two confirmed swing lows are strictly increasing simultaneously. Breakout direction = whichever boundary price closes beyond first.

## 3. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Development (2020-2022) | 28,588 | −0.000026 (p=0.103) | −0.000040 (p=0.150) | −0.000040 (p=0.260) |
| Validation (2023-2025) | 27,843 | −0.000013 (p=0.347) | +0.000000 (p=0.972) | +0.000012 (p=0.692) |

No cell approaches significance in either block on a very well-powered sample (n≈28,000/block). Development leans weakly toward the false-breakout/reversal account (a near-miss at 5m); validation shows essentially zero effect, sign drifting toward continuation at longer horizons but with negligible magnitude.

## 4. Classification

**NULL.** A decisively negative result given the sample size — neither the classical breakout-continuation prediction nor the false-breakout account is supported.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
