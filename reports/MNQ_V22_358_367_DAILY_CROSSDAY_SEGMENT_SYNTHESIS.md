# MNQ/XAU-USD v22.358-367 Segment Synthesis — Daily/Cross-Day Fresh Base Mechanisms

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.367+)
**Status:** Framework-only synthesis — no new hypothesis tested, no result altered, not logged against any variant budget. Mirrors the established checkpoint precedent (v20.7, v21.7, v22.14/22/31/48, v22.176, v22.281/289, v22.313/316, v22.320, v22.344, v22.354, v22.361).

## 1. Scope

This synthesis consolidates the fourth sub-phase of the segment begun at v22.334. This sub-phase (v22.358-367, 10 dated entries) shifted from same-day intraday constructions to genuinely daily-resolution and cross-day combinations — prior-close-vs-VWAP, its own streak, a plain lag-1 daily return autocorrelation, a daily staircase market-structure pattern, and two fresh conditioning combinations of already-tested candidates.

## 2. Tally

| Version | Construction | Classification |
|---|---|---|
| v22.358 | Prior-close-vs-VWAP → next-day return (MNQ) | MARGINAL (REVERSION) |
| v22.359 | Prior-close-vs-VWAP cross-tested on XAU/USD | NULL — doubly inconsistent |
| v22.360 | Wyckoff Effort-vs-Result | NULL |
| v22.362 | Close-vs-VWAP 2-day streak | MARGINAL (REVERSION, consistent with but not sharpening v22.358) |
| v22.363 | Daily 3-day staircase market structure | NULL |
| v22.364 | Daily lag-1 return autocorrelation, volume-timing conditioned | MARGINAL (REVERSAL, unconditioned); AFTERNOON-heavy discrimination modestly encouraging |
| v22.365 | Year-by-year replication of the AFTERNOON-heavy cell | Tempered — traces substantially to 2020 |
| v22.366 | Daily lag-1, Roll-spread illiquidity conditioning | NULL for discrimination |
| v22.367 | Gap-fill, prior-day-range conditioning | MARGINAL — strongest cell yet, but contradicts its own pre-registered account |

**9 screens this table (v22.361 was itself a synthesis, not a new hypothesis): 4 MARGINAL, 5 NULL.**

## 3. Central findings

**Two independent daily-resolution constructions (prior-close-vs-VWAP, plain lag-1 return autocorrelation) both show a real development-block REVERSION effect that fades in validation** — the same shape now documented at intraday, session, and now full-daily resolution, reinforcing that MNQ's own directional tendency, wherever it appears at all, consistently leans mean-reverting (v22.31's own cross-cutting texture, now confirmed a fourth timescale).

**Every conditioning attempt this sub-phase either found no discrimination or, notably, found the opposite ordering from its own pre-registered account** (volume-timing's AFTERNOON-heavy cell traces to 2020 alone; Roll-spread illiquidity shows no clean ordering; the gap-fill/prior-range conditioning's own strongest cell, EXPANDED-yesterday, contradicts its own continuation prediction by showing MORE fill, not less). This is now a broad, cross-cutting methodological finding in its own right: theory-motivated conditioning variables in this program very rarely confirm their own a priori mechanism even when they do surface a real development-block effect — a pattern consistent with, but going beyond, the book's own competitive-liquidity-erosion account (v22.0), since it applies to the DIRECTION of discrimination, not merely whether an effect survives validation.

**The 2-day streak requirement on the close-vs-VWAP signal (v22.362) did not sharpen the single-day finding** — a useful negative result about persistence/streak requirements generally: this program has now tested several streak-vs-single-observation pairs (Doji cluster vs. single, v22.109 vs v22.318; gap streak vs. single gap; close-vs-VWAP streak vs. single) and in no case did requiring persistence produce a cleaner, more significant result than the underlying single-observation base rate — if anything it consistently reduces power without adding real discrimination.

## 4. Segment-level running tally (v22.334 onward)

23 fresh base mechanisms/conditioning screens plus 4 cross-instrument replications now tested since v22.334: 8 MARGINAL (swing-break retest-hold, overnight confirmed-breakout continuation, Inside-Outside reversal, V-shaped capitulation reversal, prior-close-vs-VWAP reversion, close-vs-VWAP streak, daily lag-1 reversal, gap-fill/prior-range), 15 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer v22.349). Zero two-gate directional passes with surviving tradability; zero formal registrations. MNQ-OHLC ledger unchanged at 3/60, XAU-OHLC at 1/60.

## 5. Next steps, offered not decided

- Order-flow-proxy sequences (using the already-validated VPIN/BVC infrastructure in genuinely new sequence shapes, not the already-closed alt-sampling-track "repeated tests" family) remain relatively underexplored this segment.
- The strong, cross-cutting finding that theory-motivated conditioning rarely confirms its own direction is itself worth keeping in mind: future conditioning attempts should be reported with equal seriousness for BOTH directions (already standard practice) but expectations should be calibrated accordingly — a "modestly encouraging" cell is now, on this program's own accumulated evidence, more likely than not to either be power-limited noise or point the wrong way once checked further.
- `MNQ_CAA1`/`XAUUSD_ARLB1` remain entirely frozen and untouched throughout.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test.
