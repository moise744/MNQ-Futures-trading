# Phase 5 — Replication of Idea #14/H22 (Queue-Promotion Reversion) — Pre-Registration

**Written and committed before any number below is computed.**

## 1. Why this replication is warranted now

`reports/PHASE5_REPLICATION_RESULTS.md` (the original two-day extension of trials 1/2) left idea #14/H22 in
a specific, well-characterized state: **"real, directionally consistent (never significantly contradicted
across all four days tested), but power-limited by a small, sample-hungry sticky cohort"** (43–424 sticky
observations per day, against tens of thousands of "pulled" observations on the same days). Unlike idea #18
(which picked up a significant *wrong-direction* result on two of the four days and was downgraded), H22 has
never been significantly contradicted — its problem has always been reaching significance at all, not
fighting off a contradiction. This is exactly the shape of result the corpus-extension method (sessions
25–26) is suited to resolving: trial 12 (post-touch replenishment) went from single-day-exploratory to
cleanly replicated this way; idea #15 (net-drain) was tested the same way and, honestly, weakened instead.
Idea #14/H22 is the last of the three candidates flagged in `project_phase2_status.md` (session 26) for this
treatment.

## 2. Day selection — reusing the already-established extended set

**Reuses the exact nine days already fixed in `reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md`**
(first full weekday trading day of every 2020 calendar month not covered by the original four-day set):
2020-02-03, 04-01, 05-01, 07-01, 08-03, 09-01, 10-01, 11-02, 12-01. This is the third trial this set has now
been applied to (after trial 12 and idea #15), continuing the same non-cherry-picking discipline: the set
was fixed for unrelated reasons (trial 12's month-coverage) before any of these three replications existed.

## 3. What is tested

**Zero new code.** Reuses `engine.features.queue_promotion.QueuePromotionClassifier` and
`scripts/test_h22_queue_promotion.py`'s existing `run()` function completely unchanged — same
`classification_window_ns=2s`, `sticky_ratio=1.0`, same significance method (`block_bootstrap_difference`,
block_size=15, n_bootstrap=2000), same 300,000-event replay cap, same five horizons, same "prediction_holds"
definition (`sticky_mean < pulled_mean`).

## 4. Falsifiable prediction

**H22's core prediction, restated**: sticky (absorbed) promotions show more reversion-favoring (lower)
forward response than pulled (reset) promotions, at least at short-to-medium horizons (100ms–5s, where the
mechanism is most immediate — the two original days' own 30s horizon already showed a documented, open
breakdown and is not the focus here).

**If the "real but power-limited" reading is correct**: the new days should continue to show
`prediction_holds=True` (sticky < pulled) at a large majority of day-horizon cells, with **more days now
reaching statistical significance** than the two of four already found (2020-03-13 was significant at 4/5
horizons; 2020-01-02 was not significant anywhere) — since several of the nine new days plausibly have
sticky-cohort sizes large enough to move some cells from "correct direction, not significant" to
"significant," the same way trial 12's replication turned single-day significance into a multi-day pattern.

**Falsification**: if a majority of new days show `prediction_holds=False` (sticky ≥ pulled) at short
horizons, or if any new day reaches *significance in the wrong direction* (sticky significantly more
continuation-like than pulled) — the same specific trigger that weakened idea #15 this cycle — the "real,
directionally consistent" reading does not survive and must be downgraded, matching the exact treatment
already given to idea #15 under an identical trigger.

## 5. What would NOT count as a fair test

- Adjusting `classification_window_ns`, `sticky_ratio`, or any tracker parameter after seeing a result.
- Treating the already well-documented 30s-horizon breakdown (sticky flipping positive on 2020-03-13) as
  newly discovered or newly concerning if it recurs — it is a known, open question, not a fresh
  falsification, unless it now recurs with *significance* where it previously did not.
- Using 2026 data — forbidden regardless of outcome (RESEARCH_RULES.md 0.20).

## 6. Multiple-comparisons / variant-budget bookkeeping

**Replication of an existing trial (2), not a new hypothesis** — identical treatment to the two prior
replications run against this same nine-day set this cycle. **Cumulative trial count remains 12 of 18 after
this replication, regardless of outcome.**
