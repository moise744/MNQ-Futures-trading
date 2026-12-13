# Phase 8 Follow-up — Hypothesis S: Hybrid (Structural + ATR-Floor) Stop vs. Naive and Pure-ATR

**Not a new hypothesis test.** Directly answers the "Untested stop-design follow-ups" flagged at the end of
`reports/PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`: a hybrid combining the naive structural stop with an
ATR-based minimum floor, motivated by that report's own diagnosis of *why* the naive stop underperforms (it's
"triggered by exactly the behavior the mechanism predicts... too tight relative to the mechanism's own
dynamics"). Tests whether directly fixing that specific failure mode — widening the stop only when the naive
level is already tighter than a volatility floor, rather than uniformly doubling every stop's distance the way
the pure 2.0×ATR stop does — can recover most of the ATR stop's risk-adjusted improvement at a smaller capital
cost. Diagnostic Stage 2 engineering on an already-validated mechanism, not logged against the variant budget
(same convention as the two prior stop-comparison follow-ups this extends).

## Design

`hybrid_stop_distance = max(naive_distance, 1.0 × 14-day Wilder ATR)` — a floor multiple of 1.0×, chosen as the
natural midpoint between "no floor" (naive) and "always 2.0×" (the already-tested pure-ATR design), not
searched across multiple candidate floors.

## Result

| Stop | Mean | Std | SR/bet | Worst trade | Stopped-out fraction | Median distance (pts) |
|---|---|---|---|---|---|---|
| No stop | +83.69 | 380.85 | 0.2198 | −1,387.00 | 0% | — |
| Naive (day-low − 1 bucket) | +23.69 | 193.37 | 0.1225 | −285.50 | 79.3% | 52.25 |
| **Hybrid (naive, floor = 1.0×ATR)** | **+41.38** | 333.19 | **0.1242** | −444.57 | 47.9% | 228.49 |
| Pure ATR (2.0×14d) | +78.88 | 367.54 | 0.2146 | −768.62 | 16.0% | 450.81 |

**The hybrid does not deliver the hoped-for middle ground.** The floor bound on 96.4% of the 169 bets (163 of
169 — the naive stop only cleared the 1.0×ATR floor on its own 6% of the time), so this is a real, substantial
widening, not a rarely-triggered edge case. Despite that, the hybrid's risk-adjusted ratio (SR/bet = 0.1242) is
barely above the naive stop's (0.1225) and far short of the pure-ATR stop's (0.2146) — **capturing almost none
of the risk-adjusted-quality improvement** despite using roughly half the pure-ATR stop's capital requirement
(median distance 228.49pt vs. 450.81pt).

## Capital requirement (2% max risk/trade, $2.00/point MNQ)

| Design | Median stop distance | Capital for 1 contract |
|---|---|---|
| Naive | 52.25 pt | ~$5,225 |
| **Hybrid** | **228.49 pt** | **~$22,830** |
| Pure ATR (2.0×) | 450.81 pt | ~$45,080 |

## Interpretation

This is an honest negative-ish result, not a wasted test: it shows the risk-adjusted-quality benefit of widening
this mechanism's stop is **not a smooth, roughly-linear function of stop distance** — going halfway to the
pure-ATR stop's width (in capital terms) recovers only a small fraction of its quality improvement. Whatever
lets the ATR stop avoid getting whipsawed by the mechanism's own "probes deepen before reverting" dynamic
appears concentrated specifically in the wider tail of the stop-distance distribution, not accessible via a
proportionally-scaled intermediate design. A trader whose capital sits between the naive and full-ATR
requirements does not get a proportionally-better outcome from this specific hybrid construction — they would
need either the naive stop's poor risk-adjusted profile (cheap) or close to the full ATR stop's width
(expensive) to get its quality; this middle ground does not deliver a favorable tradeoff.

## Disposition

Diagnostic, not logged against the variant budget. Does not change H_S's own Category C classification or
either previously-tested stop design's own findings. Remaining untested per the original Phase 8 follow-up
list: a stop that scales with the specific breakout's own penetration depth, and other ATR multiples/periods
(e.g. 1.5× as a second floor candidate, though the result above suggests diminishing returns from a purely
linear floor-multiple search rather than a genuinely different construction).
