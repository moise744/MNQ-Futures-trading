# Phase 8 Follow-up — Hypothesis S: Penetration-Scaled Stop vs. Naive, Hybrid, and Pure-ATR

**Not a new hypothesis test.** The last remaining item from Phase 8's original "Untested stop-design
follow-ups" list: a stop that scales with the specific breakout's own Value-Area penetration depth (how far
the signal day's close fell below the prior day's Value Area Low), rather than the day's own trading range
(ATR) or a fixed buffer. Diagnostic Stage 2 engineering on the already-validated mechanism, not logged against
the variant budget.

## Design

`penetration = prior_val - close` (points below the prior Value Area Low). `stop_distance = max(5.0 points,
2.0 × penetration)` — a deeper penetration gets a proportionally wider stop, on the reasoning that a larger
initial dislocation may need more room to resolve than a shallow one.

## Result

| Stop | Mean | Std | SR/bet | Worst trade | Stopped-out fraction | Median distance (pts) | Capital for 1 contract (2% risk) |
|---|---|---|---|---|---|---|---|
| No stop | +84.96 | 378.78 | 0.2243 | −1,387.00 | 0% | — | — |
| Naive (day-low − 1 bucket) | +24.29 | 192.67 | 0.1260 | −285.50 | 78.9% | 51.25 | ~$5,125 |
| **Penetration-scaled (2.0×)** | **+46.90** | 307.54 | **0.1525** | −692.00 | 49.7% | 209.50 | **~$20,950** |
| Pure ATR (2.0×14d, prior comparison) | +78.88 | 367.54 | 0.2146 | −768.62 | 16.0% | 450.81 | ~$45,080 |

Median penetration itself: 104.75 pts (IQR 33.75–203.62) — genuinely variable across signals, confirming this
is a meaningfully signal-specific quantity, not a near-constant that would make the design collapse to a fixed
multiple in practice.

**Modest, genuine improvement over the naive stop, still well short of the pure-ATR stop.** SR/bet rises from
0.1260 (naive) to 0.1525 (penetration-scaled), and the stopped-out fraction drops from 78.9% to 49.7% — a real
reduction in the naive stop's core problem (getting triggered by the exact behavior the mechanism predicts).
But this still recovers only a modest fraction of the pure-ATR stop's quality (0.2146), despite needing
**less** capital than that pure-ATR design (~$20,950 vs. ~$45,080).

## Comparison against the other tested middle-ground design (hybrid ATR-floor stop)

| Design | SR/bet | Capital for 1 contract |
|---|---|---|
| Hybrid (naive, floor = 1.0×ATR) | 0.1242 | ~$22,830 |
| **Penetration-scaled (2.0× penetration)** | **0.1525** | **~$20,950** |

Of the two "middle ground" constructions tested, penetration-scaling does modestly better on **both**
dimensions (higher risk-adjusted return, slightly lower capital) than the ATR-floor hybrid — a genuinely
useful comparative finding — but neither comes close to matching the pure-ATR stop's 0.2146 SR/bet. This
reinforces, from a second independent construction, the conclusion already reached with the hybrid stop: the
risk-adjusted-quality benefit of widening H_S's stop is concentrated in the wide tail of the stop-distance
distribution, not smoothly accessible via a proportionally intermediate design, regardless of which specific
input (a fixed ATR floor, or the breakout's own penetration depth) is used to construct that intermediate stop.

## Disposition

Diagnostic, not logged against the variant budget. Does not change H_S's own Category C classification or
either previously-validated stop design (naive or pure ATR remain the two head-to-head-tested candidates from
the original Phase 8 work). **This closes out Phase 8's originally-flagged stop-design follow-up list** — all
three items (other ATR multiples via the hybrid-floor test, breakout-penetration scaling, and the
structural+ATR-floor hybrid) have now been tested. No further stop-design variant is currently flagged as
worth pursuing without a new mechanism-level reason (0.19/0.21) — a trader choosing among the now four tested
stop designs faces a real, fully-disclosed tradeoff: naive (cheap, worst quality), penetration-scaled or
hybrid (moderate cost, moderate quality), pure ATR (expensive, best quality) — not an unexplored design space.
