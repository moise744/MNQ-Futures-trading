# Phase 5 — Idea #1-Refined (Post-Touch Replenishment): Aggressive-Entry Cost Viability — Pre-Registration

**Written and committed before any number below is computed.**

## 1. Why this test, and why now

Idea #1-refined is, per `reports/MBO_NATIVE_ML_EVALUATION.md`'s corrected analysis, the sole remaining
well-evidenced execution-killed MBO candidate: its directional pattern (a touched thick level whose post-touch
order flow turns cancellation-dominant — "pulled" — predicts *reversion* against the original aggressor) was
cleanly **REPLICATED** across 7 of 10 tested 2020 days (`reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md`).
Its **passive** realizability failed decisively (`reports/PHASE5_H1_POST_TOUCH_STEP8_RESULTS.md`: 94%+
non-fill rate) for a specific, mechanism-level reason — a passive order needs resting size to queue behind,
but "pulled" is defined by that same size evaporating. That report explicitly named an **aggressive entry**
(cross the spread immediately once "pulled" confirms) as an untested alternative, not pursued at the time
only because it contradicted v14.0's now-removed passive-only entry-side doctrine (RESEARCH_RULES.md §0.7.3, no
longer in force under v15.0's open execution-method regime).

**This has never been tested for this specific mechanism.** `reports/PHASE4_H16_COST_VIABILITY_RESULTS.md`
(H16/Q28) tested only idea #8's *unconditional*, *passive*-fill configuration — its own "What this does NOT
establish" section explicitly states it does not cover idea #7's or idea #10's narrower results, and it
predates idea #1-refined's own Step 8 test, so it never covered this mechanism at all.

## 2. What is tested — reusing existing tooling and data, zero new code

**Re-runs the exact same, already-executed, unchanged scripts** — `scripts/test_h1_post_touch_replenishment.py`
(original day, 2020-01-02) and `scripts/test_h1_post_touch_replication.py` (the same nine already-established
2020 days) — with no modification to `ThinBookImpactClassifier`, thresholds, or the classification window.
**The only new step is extracting a number these scripts already compute internally but did not previously
report as a headline figure**: `pulled_mean`, the **absolute** mean forward markout of the "pulled" cohort
alone (not the pulled-minus-held *difference* the prior reports emphasized), at each of the five horizons.

## 3. The precise economic quantity being computed, and its sign convention — fixed before running

Per `engine/features/markout.py`, markout is signed **positive = favorable to whichever side is recorded as
filled** — and `engine/features/thin_book_impact.py` records the markout against the **original aggressor's
side** (`side=aggressor`), not a passive fill's side. Therefore:

- `pulled_mean` is signed relative to the **original aggressor**: negative means price moved *against* the
  aggressor (reversion) — consistent with the already-established "pulled → reversion" finding.
- The candidate strategy is to **fade the aggressor** (trade opposite it) once "pulled" confirms, entering
  aggressively (crossing the spread immediately, not waiting to be passively filled).
- **A fader's expected points per trade = −1 × pulled_mean.** This sign flip is fixed here, before any number
  is computed, specifically to prevent a sign error from silently inverting a loss into an apparent profit or
  vice versa.

## 4. Cost model — the same three illustrative levels already established, no new assumption invented

Reuses `reports/PHASE4_H16_COST_VIABILITY_RESULTS.md`'s own three illustrative round-trip cost levels
unchanged: **LOW ($1.00 / 0.5 points), MEDIUM ($2.00 / 1.0 points), HIGH ($4.00 / 2.0 points)** per contract.
An aggressive entry additionally pays to cross the spread on entry (not on exit, which this test's markout
horizons already measure as of the confirmation moment, i.e., exit realism is not modeled here — see §6);
Phase 2's own audit found MNQ trades near a 1-tick (0.25-point) spread most of the time, so the illustrative
LOW level (0.5 points round trip) is treated as the closest analogue to an actual 1-tick-each-way
spread-crossing cost, not assumed to be conservative or aggressive in either direction.

## 5. Falsifiable decision rule, fixed in advance

For each usable day × horizon cell: **`fader_points = -pulled_mean`**, compared against all three cost
levels. **Confirmed as cost-viable** at a given cost level if a majority of usable days clear it at a
majority of the three independent horizons (100ms/collapsed-short, 5s, 30s — matching this cycle's own
established "independent horizon" convention, since 100ms/500ms/1s are numerically identical at this tick
size). **Not supported** if a majority of days/horizons fail to clear even the LOW level. **Mixed/marginal**
reported honestly as such if the pattern splits between cost levels rather than forcing a binary read.

## 6. What would NOT count as a fair test, stated in advance

- This is a **signal-level, entry-only** diagnostic (RESEARCH_RULES.md §0.16) — no exit rule, no window/single-slot
  constraint, no realistic aggressive-entry slippage beyond the flat spread-crossing assumption, no
  consecutive-signal/occupancy handling. A full strategy would face at least these additional costs, not
  fewer — consistent with H16/Q28's own "this is the more favorable case" caveat.
- Discarding a day after seeing its result due to small `n_pulled` — every day is reported using the same
  `MIN_RELIABLE_N=3` / per-horizon `n<2` discounting rules already built into the existing scripts.
- Adjusting the cost levels after seeing results — the three levels are fixed, unchanged from H16/Q28.
- Treating a cost-viable result here as a validated strategy — it would still need Steps 9–12 (live
  observability, single-slot sequencing, full evaluation-rule realism) before Phase 8, exactly as every other
  candidate in this cycle.
- 2020-only (RESEARCH_RULES.md §0.20/§0.8); no 2026 data touched.

## 7. Multiple-comparisons / variant-budget bookkeeping

**A cost-viability application to an existing trial (idea #1-refined, trial 12), not a new hypothesis** — the
same convention already applied to H16/Q28 itself (no slot consumed) and to this cycle's other Step 8/cost
extensions. **No new variant-budget slot consumed, regardless of outcome.**
