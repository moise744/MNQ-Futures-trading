# Phase 4 — H16/Q28 (Cost Viability) — Results

Pre-registration: `reports/PHASE4_H16_COST_VIABILITY_PREREGISTRATION.md`, written and committed before any
number below was computed. Reuses `engine.features.passive_fill.PassiveFillSimulator` unchanged (idea #8's
unconditional every-promotion configuration) and `block_bootstrap_mean`'s existing `null_value` parameter
— no new engine code. Same four 2020 days, both cancel-provenance bounds, all five horizons, first 300,000
events each (discovery/falsification only, RESEARCH_RULES.md 0.20).

## Headline result

**0 of 40 (day × bound × horizon) combinations clear any of the three illustrative cost levels — not the
LOW ($1.00 round trip / 0.5 points), not the MEDIUM ($2.00 / 1.0 points), not the HIGH ($4.00 / 2.0
points).** Every single filled-order mean markout is far below even the cheapest assumed cost, and the
shortfall is statistically overwhelming (p≈0.0000 on essentially every combination — this is not a
borderline, ambiguous result).

## The scale of the gap

| Day | Bound | Best horizon's mean markout | Shortfall vs. LOW cost (0.5pt) |
|---|---|---|---|
| 2020-01-02 | pessimistic | +0.022 pt ($0.04/contract) | −0.478 pt (need ~22× more) |
| 2020-03-13 | pessimistic | +0.287 pt ($0.57/contract) | −0.213 pt (closest of any day) |
| 2020-06-15 | pessimistic | +0.003 pt ($0.01/contract) | −0.497 pt |
| 2020-03-20 | pessimistic | +0.051 pt ($0.10/contract) | −0.449 pt |

**Even the single best-performing (day, bound, horizon) combination found anywhere in this dataset**
(2020-03-13, pessimistic bound, 1s horizon: +0.287 points, $0.57/contract) **falls short of just the LOW
illustrative cost level by 0.213 points ($0.43/contract)** — and that shortfall is still statistically
significant (p=0.001), meaning it is not simply "not yet proven to clear costs," it is "proven not to
clear costs" at conventional significance. Most combinations are far worse than this best case — several
are outright negative before any cost is even subtracted.

## Interpretation

**This is not sensitive to which of the three illustrative cost levels turns out to be Earn2Trade's actual
schedule.** The gap between the measured markouts and even the cheapest assumed cost is large enough
(typically $0.40–$1.20 per contract short, against a $1.00 assumed floor) that the exact, not-yet-verified
commission figure does not change the conclusion — it would take a round-trip cost well under $0.50
(implausibly cheap for CME futures, even at favorable prop-firm/promotional rates) for even the single best
combination in this dataset to have any chance of clearing, and every other combination would still fail by
a wide margin regardless. **The sensitivity analysis approach specified in the pre-registration turned out
not to matter here — the answer is robust across the whole plausible range, which is itself informative.**

**This directly and cleanly confirms the source document's own flagged central risk** (§7: *"the whole
thing may not clear costs... sub-tick edges and small transitory volatility on liquid futures mean the fade
family could net negative after commissions and adverse selection"*) **for the specific data available: an
unconditional, every-promotion passive-fill strategy.** Combined with session 20's own finding (large,
consistent adverse selection between filled and missed orders) and this cycle's repeated inability to find
a mechanism whose *directional* prediction survives testing (idea #7 Step 8, idea #10's markout half,
idea #1, #3, #5/16 all showing null or adverse results), the picture is now complete and consistent across
three independent angles: **the raw signal is mostly absent or wrong-signed (11 mechanism trials), the fills
that do occur are adversely selected (idea #8), and even the best of what remains does not come close to
covering realistic transaction costs (this result).**

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- **This tests idea #8's unconditional configuration only** — every promotion, not filtered by any specific
  validated mechanism. It is the natural, most general dataset to start a cost-viability check with (and
  the one dataset large enough to test cheaply, since it was already computed), but it does not
  individually re-test idea #7's or idea #10's own narrower results against costs — those would need their
  own, separate cost application if pursued further, though given the scale of the gap found here, a
  materially different conclusion for a narrower, still-thin-markout subset seems unlikely without a
  fundamentally different, currently-unvalidated mechanism.
- The three cost levels are an illustrative sensitivity range, not Earn2Trade's verified schedule — RESEARCH_RULES.md
  0.8's activation-gating requirement (confirm real figures before any deployment) is unaffected by this
  result and remains required before any live money decision, even though this result shows the exact
  figure would not change the qualitative conclusion for this dataset.
- Does not include spread-crossing cost or slippage beyond what the passive-fill markout itself already
  reflects, nor any aggressive-exit cost (RESEARCH_RULES.md 0.7.3's mandated aggressive risk exits) — a full
  strategy's cost picture would be worse than this, not better, since this analysis is already the more
  favorable, purely-passive-entry case.

## Classification

**H16/Q28: ANSWERED. Cost viability is NOT supported for the tested (unconditional passive-fill)
configuration, decisively and robustly across the full plausible cost range.** This is the cycle's second
foundational, framework-prioritized question closed out (after Q23/Q43's estimation-lag answer last
session), and together they close out both items the source document named as needing to be tested before
anything else.

## Variant-budget bookkeeping

Foundational methodology work per the source document's own stated priority order — **no slot consumed.
Cumulative trial count remains 11 of 18.**
