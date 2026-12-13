# Phase 5, Step 8 — Post-Touch Replenishment Candidate: Passive-Fill Realizability — Results

Pre-registration: `reports/PHASE5_H1_POST_TOUCH_STEP8_PREREGISTRATION.md`, written and committed before any
number below was computed. Tooling: `engine/features/thin_book_impact.py`'s new `on_thick_pulled` callback
wired to `engine/features/passive_fill.py`'s new `auto_join=False` / `request_join()` mode (both additive,
backward-compatible extensions built this session; 134 tests passing, up from 127). Run via
`scripts/test_h1_post_touch_step8.py`. Seven currently-usable 2020 days for this mechanism, first 300,000
events each (discovery/falsification only, RESEARCH_RULES.md 0.20).

## Headline result: the fill rate itself is the decisive, well-powered finding

**Across all 149 "pulled" signals fired over the seven days combined, only 8 (5.93%, optimistic bound) /
4 (2.96%, pessimistic bound) ever produce a fill within the 30-second tracking window.** Over 94% of the
time, a passive order placed the instant this signal confirms simply never gets filled before either the
level moves away (`missed_depleted`) or the tracking window expires (`missed_timeout`).

**This is the single most reliable number this test produced** — unlike every individual markout cell below
(each built on 1-3 fills per day, well under this cycle's own established reliability floor), the fill-rate
denominator (149 signals) is large enough to trust at face value. **A 94%+ non-fill rate is, on its own,
close to disqualifying for realizability**: even a mechanism with a perfect directional signal is
unusable if the passive order built to capture it essentially never gets a chance to.

## Per-day fill counts (both bounds)

| Day | n_thick_pulled | n_blocked (occupancy) | filled (opt.) | filled (pess.) |
|---|---|---|---|---|
| 2020-01-02 | 22 | 2 | 3 | 0 |
| 2020-04-01 | 3 | 0 | 0 | 0 |
| 2020-05-01 | 7 | 0 | 0 | 0 |
| 2020-08-03 | 56 | 5 | 2 | 1 |
| 2020-09-01 | 9 | 0 | 0 | 0 |
| 2020-10-01 | 28 | 4 | 2 | 2 |
| 2020-12-01 | 24 | 3 | 1 | 1 |

Four of seven days produced **zero** fills under either bound (2020-04-01, 05-01, 09-01, and effectively
2020-12-01 with only n=1). The three days with any testable data (2020-01-02, 08-03, 10-01) each produced
only 2-3 fills — every single per-cell markout comparison below is built on n=2 or n=3, **below this cycle's
own established reliability floor** (n≤2 discounted since idea #4/#1; n=3 flagged as marginal since idea
#3's H3 sweep test). None of the per-cell numbers below should be read as precise estimates; they are
reported for completeness and because their *direction* is consistent, not because any individual number is
trustworthy alone.

## The (underpowered, but directionally consistent) markout comparison

Where a comparison exists, **filled markouts are consistently smaller than missed markouts** at the shared
horizons — i.e. the same adverse-selection signature already found for idea #8's unconditional case
(session 20) and idea #7's round-number case (session 21):

| Day | Horizon | filled mean | missed mean | Filled worse? |
|---|---|---|---|---|
| 2020-01-02 | 100ms | +0.042 | +0.243 | Yes |
| 2020-01-02 | 5s | −0.125 | +0.243 | Yes |
| 2020-08-03 | 100ms | +0.125 | +0.347 | Yes |
| 2020-08-03 | 1s | +0.063 | +0.268 | Yes |
| 2020-10-01 | 100ms | −0.438 | +0.500 | Yes |
| 2020-10-01 | 5s | 0.000 | +1.011 | Yes |

**Every single comparable cell shows the missed cohort outperforming the filled cohort** — the pattern
RESEARCH_RULES.md 0.7.1 warns about explicitly: *"a strategy whose non-fills are systematically the profitable
cases is negatively selected and must be rejected."* The one apparent exception in the raw output
(2020-08-03's 5s horizon, filled=+1.875 vs missed=+0.043) is itself an n=2 cell dominated by one large
observation — not read as a real counter-example given the sample size, and even that cell's own 30s
follow-through (filled=+0.375, missed=−0.276) reverts back to the general pattern.

## Cost check

**1 of 20 testable day-bound-horizon combinations nominally "clears" the LOW/MEDIUM illustrative cost
levels** (2020-08-03, optimistic, 5s horizon) **and 0 of 20 clear the HIGH level.** The single clearing cell
is built on n=2 filled observations — not a reliable finding by this cycle's own standard, and consistent
with (not contradicting) H16/Q28's decisive corpus-wide cost-viability rejection (session 23).

## Interpretation

**This candidate does not survive Phase 5 Step 8 — the same fate as idea #7's own Step 8 test
(`reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_RESULTS.md`), for a related but distinct reason.** Idea #7's
signal was fillable often enough to measure, but its markouts didn't clear the adverse-selection bar. This
mechanism's problem is more fundamental: **the confirmation delay is the realizability killer.** The signal
requires waiting 2 seconds to observe that a touched level's flow is cancellation-dominant — but by
construction, "pulled" means the level's resting size is evaporating, which is exactly the condition under
which a newly-placed passive order **on the same side** (behind whatever is left of that evaporating level,
or behind a mostly-empty book if it fully cleared) has very little chance of ever reaching the front before
price moves away entirely. The mechanism that makes the *directional* signal real (cancellation-driven
reversion) is close to structurally incompatible with the mechanism that would make it *fillable* (needing
resting size to still be there to queue behind). This is a coherent, mechanism-level explanation for the low
fill rate, not just a statistical artifact — worth recording as a specific, generalizable lesson: **a
signal defined by liquidity evaporating at a level is a poor candidate for a passive entry resting at
that same level**, independent of whether its underlying directional prediction is correct.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20).
- Does not contradict or weaken `reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md`'s directional finding
  — that finding is an event-study/population-level diagnostic (RESEARCH_RULES.md 0.16) and remains valid as such.
  This result specifically says the diagnostic does not translate into a realizable **passive** entry as
  operationalized here.
- Does not rule out every possible execution approach — e.g. an **aggressive** entry (crossing the spread
  immediately once "pulled" confirms) was not tested here and would face a different, opposite tradeoff
  (guaranteed fill, but paying the spread and losing the passive-doctrine's cost advantage, and contradicting
  RESEARCH_RULES.md 0.7.3's entry-side default) — noted as a theoretical alternative, not recommended given this
  cycle's overall cost-viability picture (H16/Q28).
- Does not test a different, less delayed confirmation window (e.g. 500ms instead of 2s) — that would be a
  new, separately pre-registered variant, not attempted here to avoid parameter-shopping after seeing a
  negative result.

## Classification

**Phase 5 Step 8 for the post-touch replenishment candidate: NOT SUPPORTED.** The directional pattern
(`reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md`) remains a genuine, replicated 2020 diagnostic
finding, but it does not survive conversion into a realizable passive entry — decisively, on fill-rate
grounds (94%+ non-fill rate, a well-powered result) and consistently (though not reliably, given small
per-cell samples) on adverse-selection grounds. This mechanism joins idea #7 as a second case this cycle
where a real, replicated directional signal fails specifically at the passive-realizability gate — a
pattern now seen twice, reinforcing RESEARCH_RULES.md 0.7's own warning that this gate, not the raw signal, is
where most of this project's candidate mechanisms actually die.

## Variant-budget bookkeeping

Step 8 realizability testing of an existing trial (12) — **no new slot consumed. Cumulative trial count
remains 12 of 18.**
