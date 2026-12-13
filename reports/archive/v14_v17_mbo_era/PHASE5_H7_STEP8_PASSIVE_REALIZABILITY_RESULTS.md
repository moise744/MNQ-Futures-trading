# Phase 5, Step 8 — Idea #7 (Round-Number Battleground): Passive-Fill Realizability — Results

Pre-registration: `reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_PREREGISTRATION.md`, written and committed
before any number below was computed. Tooling: `engine/features/passive_fill.py::PassiveFillSimulator`,
extended with one general-purpose opt-in `price_filter` parameter (round numbers only,
`is_round_number(price, 10.0)`, idea #7's original convention). Run via
`scripts/test_h7_step8_passive_realizability.py`. Same four 2020 days, `max_tracking_ns=30s`, first 300,000
events each (discovery/falsification only, RESEARCH_RULES.md 0.20). Compared directly against session 20's
already-published unconditional baseline (`reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_RESULTS.md`), not
recomputed.

## 1. Fill rate: round numbers vs. unconditional baseline

| Day | Optimistic: round / unconditional | Pessimistic: round / unconditional |
|---|---|---|
| 2020-01-02 | 5.7% / 7.0% (lower ✓) | 1.7% / 3.3% (lower ✓) |
| 2020-03-13 | 1.6% / 1.7% (lower ✓, marginal) | 1.3% / 1.2% (**higher ✗**) |
| 2020-06-15 | 9.8% / 8.5% (**higher ✗**) | 5.4% / 4.7% (**higher ✗**) |
| 2020-03-20 | 3.4% / 3.9% (lower ✓) | 2.2% / 2.6% (lower ✓) |

**Only 5 of 8 day/bound combinations show the predicted lower fill rate** (H7a's bigger-queue finding
implies harder-to-fill via idea #10's already-confirmed mechanism) — a real pattern, but **weaker and less
uniform than idea #10's own imbalance-based fill-rate finding, which was 8 of 8**. 2020-06-15 (the day
idea #7's own H7a report already flagged as anomalous — the fewest total promotions, largest effect size —
`reports/PHASE5_H7_ROUND_NUMBER_RESULTS.md`) shows a *higher* round-number fill rate on both bounds,
against the prediction.

## 2. Filled markout: round-number fills are not consistently favorable

| Day | 100ms filled (optimistic) | 5s filled (optimistic) |
|---|---|---|
| 2020-01-02 | −0.036 | −0.021 |
| 2020-03-13 | +0.212 | −0.261 |
| 2020-06-15 | −0.003 | −0.228 |
| 2020-03-20 | −0.135 | −1.096 |

Round-number fills show negative (adverse) markout on 3 of 4 days at 100ms, and 4 of 4 at 5s. Only
2020-03-13's short-horizon numbers are clearly favorable, and even there the 30s figure (+2.28 on n=23) is
large enough to suspect one or two outlier moves dominating a small sample rather than a stable pattern.
**Round-number fills, on their own terms, do not clear RESEARCH_RULES.md 0.7's bar** ("a passive strategy whose
measured post-fill markouts are negative has no edge, however good the signal looked") **on most days.**

## 3. The key comparison: is the filled-vs-missed adverse-selection gap smaller for round numbers?

Using the 100ms optimistic-bound gap (missed markout − filled markout) as the summary statistic, compared
directly against session 20's unconditional gap on the same days:

| Day | Round-number gap | Unconditional gap | Round vs. unconditional |
|---|---|---|---|
| 2020-01-02 | 0.267 | 0.185 | **larger (worse)** |
| 2020-03-13 | 0.726 | 0.603 | **larger (worse)** |
| 2020-06-15 | 0.278 | 0.304 | marginally smaller |
| 2020-03-20 | 0.665 | 0.483 | **larger (worse)** |

**On 3 of 4 days, the round-number-restricted adverse-selection gap is larger, not smaller, than the
unconditional baseline.** The one exception (2020-06-15) is a marginal improvement, not a clean reversal
of the pattern.

## Interpretation

**This is genuinely informative, and it points the opposite way from the encouraging outcome described as
possible in the pre-registration.** Restricting passive joins to round-number levels — the one mechanism
this cycle validated cleanly (H7a) — does **not** reduce exposure to the adverse-selection pattern found
unconditionally in idea #8's own test; on most days it appears to make it *worse*. The fill-rate prediction
holds only weakly (5 of 8), and filled-order markout itself is negative on the clear majority of day/horizon
combinations. **H7a's structural finding (round numbers carry bigger displayed queues) does not translate
into a realizable passive advantage** — if anything, the round-number levels that a passive order actually
manages to fill against appear to be a *worse*-selected subset than an unconditional fill, consistent with
this cycle's now-repeated finding (idea #1, #3, #5/16, and idea #10's own markout-quality half) that
conditions associated with "something forceful enough happened to break a well-defended level" tend to
correlate with adverse, not favorable, subsequent price action for whoever benefits from that break.

**This sharpens, rather than contradicts, idea #7's existing PARTIALLY VALIDATED classification.** H7a
(structural queue formation) remains validated; H7b and H7c (defense, forward response) were already
inconclusive; this result adds the missing piece — even taking H7a at face value and trying to act on it
via the most natural realistic route (a resting passive order), the outcome does not look favorable. The
composite picture across all of idea #7's sub-tests is now: **a real, replicated structural phenomenon
(bigger queues at round numbers) that has not, at any stage tested this cycle, been shown to translate into
an edge a real order could capture.**

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Small samples on several days (n=7 pessimistic-filled on 2020-01-02, n=19–23 on 2020-03-13) mean some of
  the day-level detail carries real uncertainty — the 3-of-4-days-worse pattern in the headline gap
  comparison is the more load-bearing result than any single day's exact numbers.
- This does not test a full strategy — no window realism, sizing, governor, or single-slot sequencing
  (RESEARCH_RULES.md 0.16) — it isolates specifically the fill-realizability question Step 8 asks.
- Does not retroactively change H7a's own classification (still cleanly validated as a structural fact) —
  only what can be concluded about turning it into a tradeable entry.

## Classification

**Idea #7, Step 8 (passive-fill realizability): NOT SUPPORTED.** The round-number-restricted adverse-
selection gap is larger, not smaller, than the unconditional baseline on 3 of 4 days, and round-number
filled markout is itself negative on the majority of day/horizon combinations. This sharpens idea #7's
overall standing: PARTIALLY VALIDATED (H7a) at the structural level, but with no stage of testing this
cycle — directional (H7b/H7c) or now execution (Step 8) — showing a path to a realizable edge.

## Multiple-comparisons / variant-budget note

Phase 5 Step 8 realizability testing of idea #7 (already trial 3) — **no new slot consumed. Cumulative
trial count remains 11 of 18.**
