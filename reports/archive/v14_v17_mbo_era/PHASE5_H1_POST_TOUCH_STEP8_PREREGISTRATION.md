# Phase 5, Step 8 — Post-Touch Replenishment Candidate: Passive-Fill Realizability — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.**

## 1. Why this test, and why now

`reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md` upgraded the post-touch replenishment pattern from a
single-day exploratory observation to a genuinely replicated 2020 regularity (28 of 30 usable day-horizon
cells): when a touched thick level's post-touch order flow is confirmed cancellation-dominant ("pulled") 2s
after the touch, price tends to move against the original aggressor. That report explicitly named this a
**candidate fade-family entry hypothesis** — "fade the aggressor once a touched thick level's post-touch
order flow is confirmed cancellation-dominant" — not yet a validated strategy rule, and flagged Phase 5
Steps 8-12 as the required next work before it could be treated as one.

**This is Step 8**: does this signal survive being converted into a realizable **passive** entry (RESEARCH_RULES.md
0.7.3's default doctrine), given that this cycle has already found decisive, corpus-wide evidence of
adverse selection in unconditional passive fills (idea #8, session 20) and that cost viability failed
decisively for the unconditional case (H16/Q28, session 23)? A directionally-real signal is not the same
question as a fillable, profitable-after-frictions one — RESEARCH_RULES.md 0.7: *"a passive strategy whose measured
post-fill markouts are negative has no edge, however good the signal looked."*

**A critical realism point, stated explicitly before any number is computed:** the classification signal
("pulled") is only knowable 2 seconds *after* the touch — the post-touch window itself is the confirmation
delay. Any passive order this mechanism could place is placed **at t=2s**, not at the touch instant. The
original replication's markouts (measured from the touch instant, t=0) cannot be read as this strategy's
achievable edge, because 2 full seconds of the move may already have happened before an order could exist.
**This test measures the markout from the actual entry/fill instant forward, using the existing
`PassiveFillSimulator`/`MarkoutTracker` machinery exactly as built** — which already does this correctly by
construction (it records fills at their true fill timestamp, not at signal time) — precisely so this
2-second-lag realism is not silently lost.

## 2. What is tested

**Reuses two pieces of already-validated infrastructure, extended with two small, additive, backward-
compatible hooks (this session) — no reimplementation:**

1. `engine.features.thin_book_impact.ThinBookImpactClassifier`'s new `on_thick_pulled` callback: invoked the
   instant a touch classifies "pulled" (identical classification logic already tested in sessions 24's
   original and replication reports, completely unchanged).
2. `engine.features.passive_fill.PassiveFillSimulator`'s new `auto_join=False` mode plus `request_join()`:
   when the callback fires, the script calls `sim.request_join(book_builder, side=tt.side, ts_event=now)` —
   joining a simulated passive order **on the same side as the originally-touched level** (i.e. the fade
   direction: if a thick ASK was touched and gets pulled, we join a simulated ASK, expecting the reversion
   this mechanism predicts, matching `MarkoutTracker`'s convention that a filled ASK benefits from price
   *falling* afterward). Every other mechanism of the simulator — both cancel-provenance bounds, missed-fill
   accounting, timeout handling — is unchanged and reused exactly as validated in session 20.

**`max_tracking_ns=30s`** (unchanged from every prior use this cycle). One simulated order per side, exactly
as the existing infrastructure already enforces — if a "pulled" event fires while a simulated order from an
earlier "pulled" event on the same side is still outstanding, `request_join` is a no-op (already-tracking
case, tested in this session's regression suite) and that second signal is **logged as blocked**, not
silently dropped, mirroring RESEARCH_RULES.md 0.16's single-slot occupancy-and-blocked-signal discipline even at
this diagnostic stage.

## 3. Data

**All seven currently-usable 2020 days for this mechanism** (2020-01-02, 04-01, 05-01, 08-03, 09-01, 10-01,
12-01 — the four with `n_held≥3 and n_pulled≥3` from the original trial plus the six from the replication,
minus the three discounted-for-small-n days), first 300,000 events each. This is not a fresh replication
(no new days needed to answer a realizability question) — discovery/falsification only, RESEARCH_RULES.md 0.20.

## 4. What counts as informative, stated before looking

Following RESEARCH_RULES.md 0.7's own required reporting, in order of how directly each bears on viability:

1. **Fill rate** (both bounds): what fraction of "pulled" signals actually produce a fill within 30s, versus
   missed (depleted or timeout)? A very low fill rate would mean the confirmed reversion move has typically
   already happened by the time an order could join, or that the level moves away before ever being
   reachable — itself informative about realizability regardless of markout quality.
2. **Filled-order post-fill markout**, both bounds, all five horizons — the direct test of RESEARCH_RULES.md 0.7's
   bar: is it positive (favorable to the fade direction) net of nothing yet, i.e. before any cost is
   applied?
3. **Filled-vs-missed markout gap**, compared against idea #8's already-published unconditional baseline
   (`reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_RESULTS.md`) and idea #7's already-published Step 8 result
   (`reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_RESULTS.md`) — is this signal's adverse-selection profile
   similar, better, or worse than what this cycle has already found for an unconditional passive order and
   for idea #7's round-number-conditioned one?
4. **Cost check**, reusing H16/Q28's own illustrative sensitivity levels (LOW/MEDIUM/HIGH = 0.5/1.0/2.0
   points round-trip) and `block_bootstrap_mean`'s `null_value` parameter exactly as built in session 23 —
   does the filled markout clear any of them?

**What would be encouraging** (not sufficient on its own — no window/sizing/governor/single-slot sequencing
is applied here either): a workable fill rate, a filled markout significantly positive at short-to-medium
horizons, and a filled-vs-missed gap smaller than the unconditional baseline.

**What would NOT be encouraging, and would sharpen (not contradict) the replication finding**: a filled
markout that is flat, negative, or does not clear even the lowest illustrative cost level — meaning the
real, replicated directional pattern exists at the population level but is not capturable by an actual
resting order, the same fate as idea #7's Step 8 result.

## 5. What would NOT count as a fair test

- Placing the simulated order on the opposite side, or at the touch instant instead of the confirmation
  instant — either would misrepresent what this mechanism could actually do live.
- Tuning `max_tracking_ns`, the day set, or any classifier threshold after seeing a result.
- Treating a favorable result as a validated, tradable strategy — still missing window realism, sizing, the
  equity governor, and single-slot sequencing (RESEARCH_RULES.md 0.16) across a full multi-signal path.
- Using 2026 data — forbidden regardless of outcome (RESEARCH_RULES.md 0.20).

## 6. Variant-budget bookkeeping

This is Step 8 realizability testing of an already-existing trial (12), exactly the precedent set for idea
#7's own Step 8 test (`reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_PREREGISTRATION.md` §1) — **no new slot
consumed. Cumulative trial count remains 12 of 18.**
