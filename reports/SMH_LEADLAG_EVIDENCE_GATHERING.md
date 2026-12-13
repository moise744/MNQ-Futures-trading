# Evidence-Gathering: Semiconductor (SMH) Lead-Lag vs. MNQ — Extreme-Subset "Hit" Fails the Decile-Gradient Check

**Not a pre-registered hypothesis test.** A widely-repeated practitioner claim ("semis lead the market") with
**no academic paper found grounding it** (searched specifically; genuinely absent, unlike every other candidate
this session's research passes surfaced) — tested anyway per RESEARCH_RULES.md 0.15, with an explicitly lowered prior
stated up front per 0.7's staleness gate.

## 1. The claim and construction

Mechanism (as usually stated): semiconductors are the most cyclical, highest-beta, most forward-looking
Nasdaq-100 subsector, so sector information should show up in SMH before propagating to the broader
cap-weighted index. Tested SMH (Yahoo Finance) vs. MNQ, 2020-2023, 1006 matched days. Premise confirmed: same-
day correlation r=+0.835, p<0.0001 (expected, both track Nasdaq-adjacent baskets).

## 2. Results, in the order they were found

**Checks 1-2 (pooled lead-lag, 1d-lagged SMH return and 5d-accumulated SMH-minus-MNQ spread, vs. forward
returns at 1/5/20d)**: clean null everywhere, all p>0.44.

**Check 3 (extreme subset — top decile of 5d SMH-outperformance, 20d forward)**: an unplanned "hit" —
mean=+440.20pt vs. baseline +133.30pt, **p=0.0020**.

Rather than report this at face value, it was run through the same scrutiny that has caught five other
near-misses this session:

- **Check 4 (regime breakdown)**: no single year is significant even naively (all p>0.14) — the classic shape
  of a clustered-episode or noise artifact.
- **Check 5 (bet-independence)**: 98 raw "extreme" days reduce to 34 distinct episodes — real clustering, but
  not severe enough alone to explain the result (unlike VIX9D-slope's ~9-events-from-101-days).
- **Check 6 (momentum-confound control)**: MNQ's own trailing-momentum extreme subset shows no elevated
  forward return at all (p=0.724), and only 21% of days overlap with the SMH-extreme subset — this is **not**
  simply a generic bull-regime/momentum confound in disguise.
- **Check 7 (year-direction agreement)**: all four years show a positive mean in the extreme subset (and 3 of
  4 a positive median) — directionally consistent, not a sign-flipping artifact.
- **Check 8 (decile gradient) — decisive**: forward 20d return across deciles 0-8 shows **no trend at all**
  (+135, +145, +228, +109, +112, **−67**, +7, +139, +68 — bouncing with no monotonic pattern, one decile even
  negative), then decile 9 alone spikes to +440/+561. A genuine, mechanism-driven relationship should show some
  gradient across the distribution, not a discontinuous cliff isolated to the single most extreme decile.

## 3. Interpretation

**The extreme-subset "hit" does not survive the gradient check, and is closed as noise, not a finding.**
Unlike the OpEx-day-of-week catch (where a plausible alternative mechanism explained the confound) or the
52-week-high catch (a clear methodology bug), this one is a cleaner case of **multiple-comparisons risk within
a single Discovery-phase exploration**: eight different cuts were tried on one dataset before finding one
(top-decile, 20d horizon) that cleared conventional significance, and that one cut fails the most diagnostic
follow-up (no gradient). This is exactly the pattern RESEARCH_RULES.md 0.7's threshold-artifact-risk check is designed
to catch — a result concentrated at one specific cutpoint, absent at neighboring cutpoints, is a sign of noise
dressed up as structure, not genuine structure.

## 4. Disposition

**Closed. No lead-lag relationship between SMH and MNQ survives scrutiny.** Worth recording as a clean example
of the session's own discipline working as intended — an unplanned "hit" was neither reported at face value
nor silently dismissed, but run through a full sequence of checks (clustering, confound control, directional
consistency, gradient) before reaching a disposition, and the final, most diagnostic check settled it. No
variant-budget cost.
