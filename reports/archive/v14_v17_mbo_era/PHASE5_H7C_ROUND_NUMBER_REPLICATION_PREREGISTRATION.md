# Phase 5 — Replication of H7c (Round-Number Forward Price Response) — Pre-Registration

**Written and committed before any number below is computed.**

## 1. Why this replication is warranted now, not before

`reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_RESULTS.md` tested, on the same four 2020 days used
throughout idea #7 (2020-01-02, 2020-03-13, 2020-06-15, 2020-03-20), whether promotions landing on a
round-number price show a more reversionary forward response than non-round promotions. Result:
**INCONCLUSIVE, directionally suggestive** — 3 of 4 days negative (matching the prediction) across all three
independent horizons, but only 1 of 4 days reached significance (bar required 2). The report's own "What
this does NOT establish" section named the natural next step explicitly: *"a larger sample (more 2020
discovery days) is examined... flagged as the natural way to increase power on this specific sub-test if it
is pursued further, rather than declaring victory or defeat on four days."*

Three sibling flagged/underpowered results from this same cycle (idea #1-refined/"trial 12", idea #15, idea
#14/H22) were already given exactly this treatment in sessions 25–27, using a fixed nine-day extension set.
H7c was not — an oversight surfaced while evaluating a possible MBO-native ML direction this session
(`reports/MBO_NATIVE_ML_EVALUATION.md`). This closes that gap using the identical, already-established
convention, before any execution-method question for idea #7 is considered.

## 2. Day-selection rule — reusing the exact, already-established nine-day set, unchanged

**No new day-selection judgment is made here.** The nine days used identically for the idea #1-refined,
idea #15, and idea #14/H22 replications are reused verbatim — the first full weekday trading day of every
2020 calendar month not covered by H7c's own original four days (Jan, Mar, Jun), with the same Sunday-partial-
session substitutions already documented and justified in
`reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md` §2:

| Month | Day used |
|---|---|
| Feb | 2020-02-03 |
| Apr | 2020-04-01 |
| May | 2020-05-01 |
| Jul | 2020-07-01 |
| Aug | 2020-08-03 |
| Sep | 2020-09-01 |
| Oct | 2020-10-01 |
| Nov | 2020-11-02 |
| Dec | 2020-12-01 |

Reusing the identical set (rather than choosing fresh days) is deliberate: it is the least-arbitrary choice
available, avoids any appearance of day-shopping for this specific sub-test, and keeps every replication in
this cycle directly comparable on the same underlying day sample.

## 3. What is tested — identical tooling and parameters, no changes

**Zero new code.** Reuses `scripts/test_h7c_round_number_response.py`'s existing `run()` function exactly as
written — `engine/features/queue_promotion.py::QueuePromotionClassifier` with `classification_window_ns=2s`,
`sticky_ratio=1.0`, `round_increment=10.0`, all unchanged from H7a/H7b/H7c. Only the day list is extended.

## 4. Falsifiable prediction — the same bar H7c's own pre-registration set, unchanged

**Confirmation** (per H7c's original pre-registered bar, applied now across all 13 days — the original 4 plus
these 9): a more negative diff (round more reversionary than non-round) at a majority of independent horizons
on a majority of days, with at least 2 of the (now up to 13) days reaching significance at a majority of
their independent horizons in the predicted direction.

**Falsification**: a majority of days point the opposite way, or significance remains at 1 or 0 days even
with roughly 3x the day sample.

**Remains open / inconclusive** (reported honestly as such, not rounded to either side): directionally
consistent majority, but still short of 2 significant days — the same disciplined "not yet resolved" outcome
this project's other replications have reported when warranted (e.g. H7c's own original result).

## 5. What would NOT count as a fair test

- Adjusting `classification_window_ns`, `sticky_ratio`, or `round_increment` if the new days don't replicate
  cleanly — any such change is a new, separately logged trial.
- Discarding a new day's result after seeing it due to small `n_round` — every day in the pre-declared set is
  reported using the same `rc < 2 or nc < 2` insufficient-observations rule already built into `run()`.
- Treating a clean replication as itself establishing a tradeable mechanism — idea #7's own Step 8 result
  (`reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_RESULTS.md`) already found the passive-realizability gate
  NOT SUPPORTED; a stronger H7c result would sharpen idea #7's directional-signal standing, not reopen or
  override Step 8's own, independently negative finding.
- Using any 2026 data — forbidden regardless of outcome (RESEARCH_RULES.md §0.20/§0.8).

## 6. Multiple-comparisons / variant-budget bookkeeping

**This is a replication of an existing trial (idea #7, trial 3), not a new hypothesis** — per the same
convention already applied identically to the idea #1-refined/idea #15/idea #14/H22 replications.
**Cumulative MBO-cycle trial count is unaffected by this replication, regardless of outcome.**
