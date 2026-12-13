# Phase 5 — Replication of Idea #15 (Best-Level Net Order Flow) — Pre-Registration

**Written and committed before any number below is computed.**

## 1. Why this replication is warranted now

`reports/PHASE5_H15_NET_DRAIN_RESULTS.md` (trial 8) found a specific, well-characterized shape of null:
**one of the four standard days (2020-01-02) showed a large, clean, highly significant result in the
predicted direction (n=10,193 cases, p=0.0000); the other three showed no significant effect, with sample
sizes ranging from 563 to 10,193 cases — an 18x spread.** The report's own interpretation flagged this as
"the most economical explanation... is a real, modest effect obscured by uneven sample sizes, not an absent
one, though that remains an interpretation rather than a demonstrated fact," and named more data as the way
to resolve it.

Session 25 established (via `reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md`) that the owned
corpus contains the full 2020 year (314 days), not just the four days this cycle has repeatedly reused, and
demonstrated the value of extending the sample for exactly this kind of "one strong day, rest underpowered"
result (trial 12's post-touch replenishment finding went from single-day-exploratory to cleanly replicated
this way). Idea #15 is the clearest remaining candidate for the same treatment — memory
(`project_phase2_status.md`, session 25) named it explicitly as the next priority.

## 2. Day selection — reusing the already-established extended set, not drawing a new one

**This replication reuses the exact nine days already pre-registered and fixed in
`reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md`** (the first full weekday trading day of
every 2020 calendar month not covered by the original four-day set): 2020-02-03, 04-01, 05-01, 07-01, 08-03,
09-01, 10-01, 11-02, 12-01. **Reusing an already-fixed day set from a prior, unrelated trial is stronger
than drawing a fresh one** — it removes any possibility, even in appearance, that the set was chosen with
this trial's outcome in mind, since it was fixed before this pre-registration existed and was selected for
entirely different reasons (month-coverage for trial 12).

## 3. What is tested

**Zero new code.** Reuses `engine.features.net_drain.NetDrainTracker` and
`scripts/test_h15_net_drain.py`'s existing `run()` function completely unchanged — same
`drain_window_ns=1s`, `control_sample_every_n=20`, same significance method
(`block_bootstrap_difference`, block_size=15, n_bootstrap=2000), same 300,000-event replay cap.

## 4. Falsifiable prediction

**If the power-imbalance explanation is correct** (a real, modest depletion-predicts-promotion effect that
2020-01-02 alone was well-powered enough to detect): the new days should show the *same-sign* (negative,
i.e. case more depleted than control) point estimate more often than not, even where individual days don't
individually reach significance, and any new day with a comparably large case count (roughly ≥3,000, in the
range that made 2020-01-02 well-powered) should have a real chance of reaching significance in the predicted
direction.

**Falsification:** if a majority of new days show the *opposite* sign (case less depleted than control), or
if a new day with a large case count (comparable to 2020-01-02's 10,193) fails to reach significance or
reaches it in the *wrong* direction, the power-imbalance explanation does not hold and the honest reading
reverts to "no real effect beyond one day's coincidence."

## 5. What would NOT count as a fair test

- Adjusting `drain_window_ns`, `control_sample_every_n`, or any tracker parameter after seeing a result.
- Treating a same-sign-but-not-individually-significant day as confirmation on its own — the sign-consistency
  reading (§4) and any individually-significant day are reported separately, not conflated.
- Using 2026 data — forbidden regardless of outcome (RESEARCH_RULES.md 0.20).

## 6. Multiple-comparisons / variant-budget bookkeeping

**Replication of an existing trial (8), not a new hypothesis** — per the same rule already applied
identically to trial 12's own replication and to trials 1/2's original replication
(`reports/PHASE5_REPLICATION_PREREGISTRATION.md`). **Cumulative trial count remains 12 of 18 after this
replication, regardless of outcome.**
