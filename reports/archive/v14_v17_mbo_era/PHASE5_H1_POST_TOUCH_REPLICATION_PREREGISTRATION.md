# Phase 5 — Replication of the H1-Refined (Post-Touch Replenishment) Result — Pre-Registration

**Written and committed before any number below is computed.**

## 1. Why this replication is warranted now, not before

`reports/PHASE5_H1_POST_TOUCH_REPLENISHMENT_RESULTS.md` (session 24, trial 12/18) found a clean, robust,
statistically significant pattern **on exactly one day** (2020-01-02, n_thick=84 → held=43/pulled=22): a
touched thick level's post-touch cancellation predicts *reversion* against the aggressor, not the
predicted continuation. That report explicitly flagged this as single-day, unreplicated, exploratory
evidence and named the honest next step: *"an out-of-sample replication attempt for this session's
exploratory pattern using a not-yet-touched 2020 day, if one exists in the corpus"*
(`project_phase2_status.md`, session 24 recommendation #1).

**Re-inspecting the workspace at the start of this session found that this precondition is met and was
previously under-used.** `reports/PHASE2_CORPUS_AUDIT.md` documents the full owned corpus: **314 files
spanning all of 2020** (not just the four days this entire cycle has repeatedly reused). The four-day set
(2020-01-02, 2020-03-13, 2020-06-15, 2020-03-20) originated from `reports/PHASE5_REPLICATION_PREREGISTRATION.md`'s
own deliberate calm/stress replication design for ideas #18/#14 specifically, then was carried forward as
the *default* day set for every later trial purely for cross-trial comparability — not because it is the
only available discovery-corpus data. That precedent report itself (`reports/PHASE5_REPLICATION_RESULTS.md`)
already demonstrated the value of adding more days to an existing 2-day finding (it changed the
classification of idea #18 from "validated on calm days" to "weak/mostly rejected"). The same discipline is
applied here to trial 12.

## 2. Day-selection rule (fixed before looking at any new H1-refined numbers)

**The first full weekday trading day of every 2020 calendar month not already used by this cycle**, i.e.
excluding January, March, and June (already covered by the existing four-day set). This is a purely
mechanical, month-coverage rule with no relationship to any post-touch replenishment result — it was fixed
by listing the corpus's own file inventory, not by looking for a day where the pattern does or does not
appear.

**One data-quality adjustment, made transparently before running anything:** Databento's daily files follow
the actual CME session calendar (RESEARCH_RULES.md 0.6: the week opens Sunday 17:00 CT), so the chronologically
"first" file of several months is a small Sunday partial-session-open file (confirmed by file size: 3-5MB
vs. 140-220MB for a full weekday session — `2020-02-02`, `2020-08-02`, `2020-11-01` are all Sunday opens).
Using a degenerate few-hour partial session would not be a fair test of anything and would waste compute on
a day almost guaranteed to produce zero thick touches. **For any month whose chronological first file is
under 10MB, the next (full-sized) file is used instead.** This is a data-availability check on file size,
not a look at any hypothesis-relevant outcome, and is applied uniformly and stated in advance.

**Final day set (9 new days, one per remaining 2020 month):**

| Month | Day used | Note |
|---|---|---|
| Feb | 2020-02-03 | 02-02 was the Sunday-open file, substituted |
| Apr | 2020-04-01 | |
| May | 2020-05-01 | |
| Jul | 2020-07-01 | |
| Aug | 2020-08-03 | 08-02 was the Sunday-open file, substituted |
| Sep | 2020-09-01 | |
| Oct | 2020-10-01 | |
| Nov | 2020-11-02 | 11-01 was the Sunday-open file, substituted |
| Dec | 2020-12-01 | |

All nine are full-sized weekday sessions (140-217MB), confirmed before this pre-registration was finalized.

## 3. What is tested — identical tooling and parameters, no changes

**Zero new code.** Reuses `engine/features/thin_book_impact.py::ThinBookImpactClassifier`'s existing
`post_touch_window_ns` extension exactly as built and tested in session 24, and
`scripts/test_h1_post_touch_replenishment.py` exactly as written (only the `targets` list is extended to
include the nine new files; every threshold — `thin_threshold=5`, `thick_threshold=15`,
`trade_size_filter=1`, `post_touch_window_ns=2s`, `MIN_RELIABLE_N=3` — is unchanged).

## 4. Falsifiable prediction

**If the pulled→reversion / held→flat pattern found on 2020-01-02 is a real, recurring effect rather than a
one-day artifact:** a majority of the new days that produce a *usable* split (both `held` and `pulled`
cohorts ≥3, the same reliability floor already pre-declared in session 24) should show `pulled` markouts
more negative than `held` markouts, at a majority of horizons, matching 2020-01-02's direction (even if not
matching its exact magnitude or significance — with likely smaller per-day samples than 2020-01-02's
n_thick=84, most new days may not individually reach significance, which is expected and stated in advance,
not a moving of the goalposts).

**Falsification:** if a majority of usable new days show the *opposite* sign (pulled more positive/
continuation-favoring than held), or show no consistent sign at all across days, the pattern does not
replicate and must be reported as a one-day artifact — exactly as `reports/PHASE5_REPLICATION_RESULTS.md`
reported for the calm/stress split when it failed to replicate.

## 5. What would NOT count as a fair test

- Adjusting `thin_threshold`, `thick_threshold`, `post_touch_window_ns`, or `MIN_RELIABLE_N` if the new days
  don't replicate cleanly — any such change is a new, separately logged trial, not a silent fix.
- Discarding a new day's result after seeing it because its `n_thick` is small — every day in the
  pre-declared set is reported, using the same reliability-floor discounting rule already established
  (n<3 in either sub-cohort discounted, exactly as session 24's original pre-registration specified), not a
  post-hoc exclusion.
- Treating even a clean replication across all nine days as establishing a validated, tradable mechanism —
  this remains a Group E structural/conditioning diagnostic (idea #1's own stated status) that would still
  need Phase 5 Steps 8-12 before Phase 8, and would still face the same cost-viability and adverse-selection
  headwinds already documented for this cycle (H16/Q28, idea #8).
- Using any 2026 data — forbidden regardless of outcome (RESEARCH_RULES.md 0.20).

## 6. Multiple-comparisons / variant-budget bookkeeping

**This is a replication of an existing trial (12), not a new hypothesis** — per
`reports/PHASE2_SPLIT_AND_BUDGET.md`'s rule (already applied identically in
`reports/PHASE5_REPLICATION_PREREGISTRATION.md` §"variant-budget note" for trials 1/2) that day/parameter
variants of an existing trial count against that trial's own internal record, not a new slot.
**Cumulative trial count remains 12 of 18 after this replication, regardless of outcome.**
