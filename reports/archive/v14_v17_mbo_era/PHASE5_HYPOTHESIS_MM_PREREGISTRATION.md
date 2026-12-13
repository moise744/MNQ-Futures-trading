# Phase 5 — Hypothesis MM: Mechanism Development + Pre-Registration
## Idea #1-Refined (Post-Touch Thick-Level Fade), Passive-Exit Cost-Model Variant

**Status: mechanism developed and stated below; pre-registration fixed BEFORE this script has been run or any
number inspected.** Eleventh new MNQ hypothesis this continuation, and the first to reuse the project's
archived v14 MBO infrastructure — a genuinely different data type (order-book/MBO, not OHLCV-derived) from
every other candidate tested this continuation.

## 0. Why this is a legitimate, distinct test — not a reopening, and not already covered

**The underlying directional signal is already established, replicated research of record, not being
re-tested here**: `reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md` found that a 1-lot trade touching a
"thick" (well-defended) book level, followed by that level's own subsequent order flow being confirmed
cancellation-dominant ("pulled") within 2 seconds, predicts a fade (reversion against the aggressor)
replicating cleanly across 6 of 6 additional 2020 days. This finding is **not reopened, not questioned, and
not re-tested here** — it stands as-is.

**What *is* closed, decisively, under two different execution assumptions, both already tested**:
1. **Aggressive entry + aggressive exit** (`PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md`): fails realistic
   round-trip cost on 6 of 7 usable days — NOT SUPPORTED.
2. **Passive entry** (`PHASE5_H1_POST_TOUCH_STEP8_RESULTS.md`): fails realizability itself — a 94%+ non-fill
   rate, because the very condition that makes the signal directionally real (liquidity evaporating at the
   touched level) makes a passive order resting at that same level structurally unlikely to ever reach the
   front of a depleting queue.

**What was explicitly left open, by name, in the closing document itself**
(`PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md` §5): *"A materially different execution design (e.g., a
passive exit accepting some non-fill risk...) is not ruled out by this specific corrected calculation — but
any such design would need its own explicit, pre-registered cost model before being credited."* **This
hypothesis is exactly that model, and only that model** — aggressive entry (unchanged from the already-tested,
cost-failed combination), **passive exit** (the one combination genuinely never computed). This is not a
reopening under RESEARCH_RULES.md 0.22 (nothing closed is being revisited — a new, previously-unexamined execution
combination is being tested for the first time, exactly as 0.4 requires: "No order type is assumed as correct
in advance... Phase 7 must test candidate execution methods").

**Why passive EXIT is not obviously doomed by the same argument that killed passive ENTRY**: Step 8's own
"non-fillable" mechanism is specific to resting *at the touched, evaporating level itself*. The fader's exit
order rests on the *opposite* side (closing the fade position), which has no structural connection to the
specific level that was touched and pulled — a materially different fill-probability situation, not
automatically inheriting Step 8's own conclusion.

## 1. Mechanism — unchanged underlying signal; new execution-layer question only

Identical to idea #1-refined's own established mechanism. The question here is purely at the EXECUTION layer
(RESEARCH_RULES.md 0.2, v17.5): given the already-real, already-replicated directional signal, does resting the *exit*
leg passively (rather than crossing the spread aggressively on both legs) reduce round-trip cost enough to
flip the already-decisive cost-viability rejection?

## 2. Construction (frozen)

- **Data**: the same 7 usable 2020 MBO days already established by prior H1 work (`ALL_DAYS` in
  `scripts/test_h1_passive_exit_cost_viability.py`, identical to `test_h1_aggressive_entry_cost_viability.py`'s
  own list minus the two additional days that were never usable there either).
- **Entry**: unchanged, aggressive, at the moment `ThinBookImpactClassifier.on_thick_pulled` fires — entry
  price = the touch price `tt.price` (identical convention to every prior H1 markout), entry side = the
  touched level's own resting side `tt.side` (derived and verified against `aggressor_side`'s own flip logic
  before writing any code, documented in the script's own header).
- **Exit**: a passive order requested via `PassiveFillSimulator.request_join()` (`auto_join=False` mode,
  built in session 24 explicitly for this combination) on the opposite side (`aggressor_side(tt.side)`), at
  the moment of entry. **Pessimistic fill bound** used throughout (only a genuine FILL of an ahead order counts
  as queue progress) — the more conservative, more defensible bound for a cost-viability claim, consistent
  with this project's own stated preference for conservative bounds when two are available.
- **Fallback for non-fills**: `max_tracking_ns` = 30 seconds (matching this cycle's own longest independent
  markout horizon). An exit that does not fill within this window is assumed to exit aggressively at the
  prevailing mid-price at that point (via a dedicated `MarkoutTracker`, reused, not reinvented) — paying the
  full aggressive round-trip cost on top, exactly reflecting the real economics of "the passive exit didn't
  work, so the trader crosses the spread instead."
- **Cost model**: commission (LOW/MEDIUM/HIGH = $0.50/$1.00/$2.00, unchanged, H16/Q28) + entry-side spread
  (0.25pt, unchanged) on every trade + exit-side spread (0.25pt) **only** on fallback (non-filled) trades — a
  filled passive exit pays no additional spread-crossing cost, by construction.
- **Significance/decision approach**: given this project's own established precedent for H1's cost-viability
  checks (majority-of-days-clearing-a-majority-of-horizons, not a single pooled significance test, since
  per-day/per-cell samples are small and heterogeneous by nature of MBO event studies), the primary metric is
  the **pooled net mean P&L per trade at each cost level**, reported plainly rather than forced into a
  block-bootstrap framework mismatched to this data's own structure (a handful of trades per day, pooled
  across days, not a daily-resampled series).

## 3. Decision rule (frozen)

**SUPPORTED** if the pooled net mean P&L is positive at the LOW cost level. **NOT SUPPORTED** otherwise. Given
the extremely small expected sample (Step 8 found only 149 "pulled" signals total across 7 days, most blocked
by side-occupancy or never resolving even at 30s), this is explicitly expected to be an underpowered,
descriptive-leaning result — reported honestly as such regardless of outcome, not overclaimed either way.

## 4. Variant budget

Eleventh trial under the v17.4-raised 75-trial ceiling (63/75 used before this trial, 12 remaining). Logged as
`hypothesis_id="H_MM_h1_passive_exit_cost_model"`, phase 5, once results are computed.
