# Phase 5 — Replication of the H1-Refined (Post-Touch Replenishment) Result — Results

Pre-registration: `reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md` (day selection and
predictions fixed before running). Tooling unchanged from session 24
(`engine/features/thin_book_impact.py`'s `post_touch_window_ns` extension), run via
`scripts/test_h1_post_touch_replication.py`, which calls the exact same `run()` function as the original
trial. Nine new 2020 days (first full weekday trading day of every not-yet-used 2020 month), plus the
original 2020-01-02. **2020 data only** (discovery/falsification, RESEARCH_RULES.md 0.20).

## Headline finding, stated plainly

**The pulled→reversion / held→flat pattern found on 2020-01-02 replicates cleanly and strongly across the
new days.** This is the single most consistent directional finding produced anywhere in this entire v14.0
cycle — stronger and more replicated than idea #7, #10, or #14/H22's own results.

## Usability across the nine new days

| Day | n_thick | held / pulled / ambiguous | Usable? |
|---|---|---|---|
| 2020-02-03 | 26 | 2 / 21 / 3 | Discounted (held n=2) |
| 2020-04-01 | 16 | 8 / 3 / 5 | **Yes** |
| 2020-05-01 | 25 | 15 / 7 / 3 | **Yes** |
| 2020-07-01 | 9 | 0 / 6 / 3 | Discounted (held n=0) |
| 2020-08-03 | 76 | 13 / 56 / 7 | **Yes** |
| 2020-09-01 | 31 | 13 / 9 / 9 | **Yes** |
| 2020-10-01 | 39 | 6 / 28 / 5 | **Yes** |
| 2020-11-02 | 20 | 1 / 6 / 13 | Discounted (held n=1) |
| 2020-12-01 | 85 | 43 / 24 / 18 | **Yes** |

**Six of nine new days produced a usable split**, spanning February, April, May, August, September,
October, and December 2020 — good calendar diversity, not clustered in one regime or one part of the year.
Combined with the original 2020-01-02, **7 of 10 tested 2020 days (across 8 different calendar months) are
now usable evidence for this pattern.**

## Results across all usable days (held vs. pulled, diff = pulled − held)

| Day | n (held/pulled) | 100ms | 500ms | 1s | 5s | 30s |
|---|---|---|---|---|---|---|
| 2020-01-02 (orig.) | 43/22 | −0.368 **sig** | −0.368 **sig** | −0.368 **sig** | −0.455 **sig** | −0.405 **sig** |
| 2020-04-01 | 8/3 | −0.849 **sig** | −0.849 **sig** | −0.849 **sig** | −0.365 **sig** | +4.344 **sig (flip)** |
| 2020-05-01 | 15/7 | −1.768 **sig** | −1.768 **sig** | −1.768 **sig** | −1.812 **sig** | +1.343 **sig (flip)** |
| 2020-08-03 | 13/56 | −1.067 **sig** | −1.067 **sig** | −1.067 **sig** | −0.961 **sig** | −4.265 **sig** |
| 2020-09-01 | 13/9 | −0.640 **sig** | −0.640 **sig** | −0.640 **sig** | −0.679 **sig** | −0.274 **sig** |
| 2020-10-01 | 6/28 | −1.534 **sig** | −1.534 **sig** | −1.534 **sig** | −1.801 **sig** | −0.720 **sig (p=0.046)** |
| 2020-12-01 | 43/24 | −0.205 ns | −0.205 ns | −0.205 ns | −0.210 **sig** | −0.233 ns |

**Sign count across all 30 usable day×horizon cells (the pre-registered replication metric): 28 of 30
(93%) show the same negative sign as the original 2020-01-02 finding** (pulled more reversion-favoring than
held); only 2 cells — both at the 30s horizon, on 2020-04-01 and 2020-05-01 specifically — flip to the
opposite sign, and both of those are themselves statistically significant in that flipped direction, not
noise-level flickers. **At the three shortest horizons (100ms, 500ms, 1s) — identical within a day because
markout resolution granularity ties them together at this tick size — the sign is negative on every single
one of the 7 usable days, 21 of 21 cells, with 6 of 7 days individually significant.** The pattern is at its
cleanest and most universal at the horizons closest to the mechanism itself; the 30s horizon (the two
flips, plus 2020-12-01's non-significant cells) is where noise and longer-horizon regime effects start to
compete with the immediate microstructure signature.

## Reading against the pre-registered falsification bar

**Pre-registered prediction: a majority of usable new days show `pulled` more negative than `held`, at a
majority of horizons.** Met decisively — 6 of 6 usable new days show the predicted sign at a majority (4-5
of 5) of horizons, and the aggregate cross-cell rate (93%) is far above any reasonable bar for "replicates."
**This is not a marginal or borderline replication.**

## Interpretation

**The exploratory finding from `reports/PHASE5_H1_POST_TOUCH_REPLENISHMENT_RESULTS.md` is upgraded from
"single-day, exploratory" to a genuinely replicated 2020 discovery-corpus regularity.** Restated precisely,
now with cross-day support: **when a nominally thick (≥15 displayed) resting level is touched by a 1-lot
trade and, within 2 seconds, the level's own subsequent order flow at that price is cancellation-dominant
(more cancelled than filled), price tends to move *against* the original aggressor's direction — i.e. the
touch reverts. When the level instead absorbs more than it sheds (held), the forward response is much
closer to flat.** This still contradicts idea #1's own originally-stated mechanism (which predicted
cancellation would *amplify* continuation, not produce reversion) — the *direction* of idea #1's own
"inventory-driven cancellation" reasoning remains wrong, but the underlying empirical regularity it pointed
toward (post-touch order flow at the level carries real information the static pre-touch depth does not) is
now well-supported.

**This is now a candidate for promotion from a Group E structural/conditioning diagnostic to an actual
fade-family (Group B) entry hypothesis**, stated as a fresh, falsifiable proposition for any future test:
*"fade the aggressor's direction once a touched thick level's post-touch order flow is confirmed
cancellation-dominant."* This would need its own thesis-invalidation function, passive-realizability test
(Phase 5 Step 8), live-observability classification (Step 9), and the rest of Steps 10-12 before being
anywhere near a strategy rule — none of that has been done yet, and this report does not claim otherwise.

## Reliability caveats

- **Three of nine new days remain unusable** (2020-02-03, 2020-07-01, 2020-11-02) — small, thick-touch-poor
  days, consistent with this cycle's repeated finding (idea #1 session 18, idea #4) that displayed-size
  thresholds are more restrictive on this corpus than intuition suggests. This is not evidence against the
  pattern; it is a sample-availability constraint, stated honestly rather than glossed over.
- The two 30s-horizon sign flips (2020-04-01, 2020-05-01) both come from the smallest usable samples
  (n_pulled=3 and n_pulled=7 respectively) — exactly where a single large observation can flip a mean, and
  both are flagged, not hidden.
- **All ten days tested are still 2020 only** (RESEARCH_RULES.md 0.20) — this is real, replicated evidence that the
  mechanism *exists* and *survives falsification attempts on unseen days*, which is exactly what 2020 is
  for; it is explicitly **not** license to estimate a 2026 hit rate, win rate, or expectancy from these
  numbers. Any such calibration must wait for the 2026 development months.
- Still a signal-level, event-study diagnostic (RESEARCH_RULES.md 0.16) — no fill probability, queue position at
  entry, execution cost, single-slot occupancy, or window constraint applied yet.
- Given this cycle's already-established, decisive cost-viability finding (H16/Q28: 0/40 combinations clear
  any illustrative cost level) and adverse-selection finding (idea #8), even a well-replicated directional
  pattern like this one faces a demonstrated, high bar before it could plausibly become a viable strategy
  rule — replication answers "is the pattern real," not "is it tradable after realistic frictions." That
  question is Step 8, not yet attempted for this specific mechanism.

## What this does NOT establish

- 2020-only; no 2026 calibration claim.
- Not a validated strategy — no fill model, no cost model, no window/single-slot/evaluation-rule realism
  applied to this specific mechanism yet.
- Does not resolve *why* cancellation predicts reversion rather than continuation (idea #1's own stated
  mechanism predicted the opposite) — the "illusory wall" interpretation offered in the original results
  report remains a plausible, unvalidated reading, not a demonstrated causal story.
- Does not itself change any other mechanism's classification this cycle.

## Classification

**H1-refined / post-touch replenishment character: UPGRADED from single-day exploratory to REPLICATED
(2020 discovery corpus).** The originally pre-registered *directional prediction* (pulled = more
continuation) remains REJECTED; the empirically-supported *opposite* pattern (pulled = more reversion,
held = near-flat) is now a genuine, cross-day, falsification-surviving finding — the strongest directional
result of the v14.0 cycle to date — and is promoted to an explicit candidate fade-family entry hypothesis
for further Phase 5 development (Steps 7-12), not yet a validated strategy rule.

## Multiple-comparisons / variant-budget bookkeeping

Per the pre-registration, this is a replication of existing trial 12, not a new hypothesis.
**Cumulative trial count remains 12 of 18.**
