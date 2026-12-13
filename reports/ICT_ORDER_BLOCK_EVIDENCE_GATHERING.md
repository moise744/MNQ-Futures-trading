# Evidence-Gathering: ICT "Order Block" — Clean, Well-Powered Null

**Not a pre-registered hypothesis test.** Part of the owner-requested ICT deep-dive. Verified via primary-source
web research before operationalizing (RESEARCH_RULES.md §0.15).

## 1. The claim

An order block is the last candle of opposite color immediately before a strong impulsive move — theorized to
mark where large institutional orders were placed (the absorption that preceded the impulse). Price is
expected to later return to that candle's range and continue in the impulse direction — structurally the same
trading claim as the Fair Value Gap test (`ICT_FVG_EVIDENCE_GATHERING.md`), but with a different zone-definition
rule (the opposing candle's own range, not a 3-candle gap).

**Mechanism** (§0.6, independently developed — source gives "institutional order placement" as pattern
language): the candle immediately preceding a fast impulsive move is where the last absorption of opposite-
direction flow happened before that flow was overwhelmed; if a large participant was accumulating there,
unfilled remaining size may still be resting nearby, or the same participant may add more if price revisits.
**Named loser**: traders who chase the impulse itself, with no reference to where the preceding absorption
happened.

"Impulsive move" is operationalized via the CUSUM shock detector already built and validated for Hypotheses
G/O (2 standard deviations of 1-minute log returns), rather than inventing a new, untested threshold
(RESEARCH_RULES.md §0.11). Order block = the nearest opposite-colored candle within 5 bars before the shock (a stated,
non-tuned scan-back cap).

**Mechanism-timeframe check (§0.16)**: execution-algorithm/institutional-absorption mechanism, seconds to
minutes — 1-minute OHLCV, full 2020-2023 development block, no MBO needed.

## 2. Method

Detected 170,601 CUSUM shock events (same threshold as G/O), matched each to the last opposite-colored candle
within 5 bars back, then scanned forward (causal, capped at 240 bars) for the first bar touching that candle's
[low, high] zone. For touched order blocks, computed the continuation-direction markout from the touch bar's
close at 5/15/30/60-minute horizons against the standard unconditional baseline.

## 3. Results

**Detection**: 161,396 order blocks identified; 147,906 (91.6%) touched within the 240-bar window.

| Horizon | n | Mean | 95% CI | p | Baseline | Excess |
|---|---|---|---|---|---|---|
| 5m | 147,904 | +0.013 | [-0.085, +0.112] | 0.788 | +0.026 | -0.012 |
| 15m | 147,904 | -0.048 | [-0.205, +0.107] | 0.537 | +0.076 | -0.125 |
| 30m | 147,904 | -0.140 | [-0.357, +0.067] | 0.190 | +0.153 | -0.293 |
| 60m | 147,904 | -0.080 | [-0.361, +0.188] | 0.545 | +0.306 | -0.386 |

**No horizon is statistically significant, and every horizon's excess over baseline is negative.** A clean,
well-powered null (n=147,904), the same pattern as the Fair Value Gap continuation-entry test.

## 4. Interpretation

Order blocks and Fair Value Gaps are two different zone-definition rules built on the same underlying claim
(price returns to a "special" zone left behind by an impulsive move, then continues) — and both now show the
identical result: the zone genuinely gets revisited (91.6% touch rate here, 95.5% for FVGs), but revisiting it
carries no forward-looking directional information beyond ordinary drift. Two independent operationalizations
of essentially the same underlying "smart money footprint" story, tested on real MNQ data, both null.

## 5. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Not carried forward
to pre-registration — clean, well-powered null.
