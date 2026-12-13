# Phase 5, Step 8 — Idea #7 (Round-Number Battleground): Passive-Fill Realizability — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Session 20's idea #8
result (`reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_RESULTS.md`) found clean, corpus-wide adverse
selection in *unconditional* passive fills (joining at every promotion) and flagged a signal-conditioned
version — restricting joins to a specific, already-classified mechanism — as the clearest, highest-priority
next step. This is that step, applied to **idea #7** (round-number battleground): does a passive order
that specifically targets round-number levels experience the same adverse-selection pattern found
unconditionally, a worse one, or a better one?

## 1. Why idea #7, and why this does not consume a new trial slot

Idea #7 is the strongest surviving finding this cycle (H7a validated cleanly on all 4 days,
`reports/PHASE5_H7_ROUND_NUMBER_RESULTS.md`) and the only mechanism whose entry condition is **causally
trivial to compute** — `is_round_number(price)` is known the instant a level becomes best, no waiting or
retrospective classification required (unlike idea #14/H22's sticky/pulled label, which is only known 2s
after the fact and whose real-time analog, idea #11, was already tested and rejected). **This is Phase 5
Step 8 for an already-classified mechanism, not a new hypothesis** — per
`reports/PHASE2_SPLIT_AND_BUDGET.md`'s own distinction (mirrored by idea #8's own bookkeeping last
session), realizability testing of an existing finding does not consume a new mechanism slot. Cumulative
trial count remains **11 of 18** after this test.

## 2. What is measured

**Reuses `engine.features.passive_fill.PassiveFillSimulator` unchanged**, with one new, general-purpose,
opt-in constructor parameter: `price_filter: Callable[[float], bool] | None = None`. When set, a
simulated join is only created for a promotion whose landing price satisfies the filter — every other
mechanism of the simulator (both cancel-provenance bounds, missed-fill markouts, timeout handling,
imbalance tagging) is untouched and reused exactly as validated last session. Here,
`price_filter = lambda p: is_round_number(p, increment=10.0)` — the identical, already-tested,
pre-registered convention from idea #7's original test
(`reports/PHASE5_H7_ROUND_NUMBER_PREREGISTRATION.md`).

**Three things are reported, none with an invented pass/fail bar of its own — this continues idea #7's own
classification, it does not create a new one:**

1. **Round-number fill rate**, compared against the unconditional baseline already measured last session
   (`reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_RESULTS.md`'s per-day fill rates). H7a already
   established round numbers carry bigger displayed queues; idea #10's already-confirmed mechanism (bigger
   same-side queue → lower fill rate) predicts round-number fill rate should be **lower** than the
   unconditional baseline — a expected, confirmatory cross-check, not a new claim.
2. **Round-number filled-vs-missed markout gap**, compared against the unconditional gap already measured
   last session. This is the genuinely new question: is round-number's own adverse-selection gap **similar
   in scale**, **worse**, or **better** than the unconditional baseline? A materially smaller gap would be
   the first evidence this cycle that a specific, targeted entry condition can partially escape the general
   adverse-selection pattern; a similar or larger gap would mean round-number's structural
   "battleground" character does not help, and may hurt, realizability.
3. **Round-number filled markout itself**, at each horizon — does a round-number fill show *favorable*
   post-fill markout on its own terms (matching RESEARCH_RULES.md 0.7's bar: "a passive strategy whose measured
   post-fill markouts are negative has no edge, however good the signal looked"), independent of the
   missed-fill comparison.

## 3. What would count as informative, one way or the other — stated before looking

- **A materially smaller filled-vs-missed gap than the unconditional baseline, with round-number filled
  markout itself non-negative**, would be a genuinely encouraging sign for idea #7's realizability — the
  first such result this cycle — though still short of a full strategy validation (no window, no sizing,
  no governor).
- **A gap similar to or larger than the unconditional baseline, or a negative filled markout**, would mean
  round-number's structural finding (H7a) does not translate into a realizable passive edge — consistent
  with, not contradicting, idea #7's existing PARTIALLY VALIDATED classification (which already flagged the
  directional legs, H7b/H7c, as inconclusive) and would sharpen it further, the same way idea #3 sharpened
  idea #14/H22 last cycle.
- **Untestable**: if round-number promotions are too rare a subset of all promotions to produce a workable
  fill/miss sample within a day (a real risk, given H7a's own counts — 422-1,463 round promotions per day
  out of tens of thousands total), reported honestly, matching this cycle's established discipline (#4,
  #1's small-n handling).

## 4. What would NOT count as a fair test

- Tuning the round-number increment (10.0) or any PassiveFillSimulator parameter (`max_tracking_ns=30s`,
  the imbalance thresholds) after seeing a result — all fixed, reused unchanged from prior sessions.
- Treating a favorable result as validating idea #7 as a tradable strategy — still missing window
  realism, sizing, the equity governor, and single-slot sequencing (RESEARCH_RULES.md 0.16).
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.

## 5. Method

- **Data:** same four 2020 days used throughout this cycle, first 300,000 events each — discovery/
  falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** one opt-in parameter added to `PassiveFillSimulator.__init__` (`price_filter`), applied at
  the single point a new `SimulatedPassiveOrder` is created — no other logic touched, verified
  byte-identical for existing callers via regression test.
- **Comparison baseline:** last session's already-computed, already-published unconditional results
  (`reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_RESULTS.md`) — not recomputed, reused directly.

## 6. Variant-budget bookkeeping

This is Step 8 realizability testing of idea #7 (already trial 3) — **no new slot consumed. Cumulative
trial count remains 11 of 18.**
