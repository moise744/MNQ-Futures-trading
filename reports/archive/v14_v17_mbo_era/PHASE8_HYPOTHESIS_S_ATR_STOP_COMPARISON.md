# Phase 8 Follow-up — Hypothesis S: ATR-Based Stop vs. Naive Stop, Risk-Adjusted

**Not a new hypothesis test.** Directly answers RESEARCH_RULES.md §0.18's still-open research question ("ATR's
evidentiary status for stop placement... assumed neither useful nor useless — researched") in the concrete
context of the already-SUPPORTED Hypothesis S, motivated by Phase 8's own finding that a naive structural stop
(breakout day's low) hurt mean return because the mechanism itself implies price often probes deeper before
reverting. Tests whether a volatility-scaled (ATR) stop, deliberately wider, performs better — per RESEARCH_RULES.md
§0.2's head-to-head-testing requirement, not assumed.

## Result

| Stop | Mean | Std | SR/bet | Worst trade | Stopped-out fraction |
|---|---|---|---|---|---|
| No stop | +83.69 | 380.85 | 0.2198 | −1,387.00 | 0% |
| Naive (day-low − 1 bucket) | +23.69 | 193.37 | 0.1225 | −285.50 | 79.3% |
| **ATR (2.0× 14-day Wilder ATR)** | **+78.88** | 367.54 | **0.2146** | −768.62 | **16.0%** |

**The ATR-based stop clearly beats the naive stop on every dimension that matters**: nearly matches the
no-stop mean return (+78.88 vs. +83.69 — a small cost), triggers far less often (16% vs. 79.3%), and still
meaningfully caps tail risk relative to no stop at all (worst trade improves by ~45%, −768.62 vs. −1,387.00).
Its risk-adjusted ratio (0.2146) is nearly identical to the no-stop case and clearly ahead of the naive stop's
0.1225 — the naive stop's lower variance does not compensate for how much mean return it sacrifices.

**Why**: the naive stop is triggered by exactly the behavior the mechanism predicts (probes often deepen before
reverting) — it is too tight relative to the mechanism's own dynamics. A volatility-scaled stop gives the trade
room consistent with the market's actual current volatility, rather than an arbitrary structural level.

## The real tradeoff: capital requirement scales with stop width

The ATR stop is *wider*, not narrower, than the naive stop (median 450.81 pts vs. 52.25 pts) — better
risk-adjusted performance here comes at the cost of a much larger position-sizing requirement:

| Capital | Risk/trade | Contracts at ATR stop | Tradeable at 1 contract? |
|---|---|---|---|
| $400 | 3% | 0.013 | **No** |
| $2,000 | 3% | 0.067 | **No** |
| $10,000 | 2% | 0.222 | **No** |
| $50,000 | 2% | 1.109 | **Yes** |

The naive stop needed roughly $10K to clear 1 contract (Phase 8's original finding); the better-performing ATR
stop needs roughly **$50K**. This is a genuine, stated tradeoff — better risk-adjusted trade quality vs. a
meaningfully higher capital floor — not a free improvement, and not resolved here in either direction.

## Disposition

Diagnostic, not logged against the variant budget. This does not select a final stop methodology — only two
candidates have now been tested (naive structural, and one specific ATR multiple/period combination), and
neither is adopted as final. **UPDATE 2026-08-10**: the hybrid follow-up (structural stop with an ATR-based
minimum floor) has now also been tested — `reports/PHASE8_HYPOTHESIS_S_HYBRID_STOP_COMPARISON.md` — and did
NOT deliver a favorable middle ground (SR/bet 0.1242, barely above naive's 0.1225, despite using ~half the
pure-ATR stop's capital). **UPDATE 2026-08-12**: the penetration-scaled stop has also now been tested —
`reports/PHASE8_HYPOTHESIS_S_PENETRATION_SCALED_STOP.md` — a modest, genuine improvement over naive (SR/bet
0.1525, ~$21K capital), slightly ahead of the hybrid design on both dimensions, but still well short of the
pure-ATR stop. **All originally-flagged stop-design follow-ups are now tested and compared; none is closer to
final than the original naive/pure-ATR pair.** RESEARCH_RULES.md §0.18's ATR question is answered narrowly and honestly
for this one mechanism and this one stop design, not generalized to "ATR stops are better" as a project-wide
conclusion.
