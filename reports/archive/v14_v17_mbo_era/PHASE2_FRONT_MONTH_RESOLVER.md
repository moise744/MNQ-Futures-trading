# Phase 2 — Outright/Spread Classification and Front-Month Resolution

Addresses a gap flagged twice in project history: "front-month resolver still same-day hindsight,"
compounded by a finding from this session (`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`) that the
corpus also multiplexes calendar-spread instruments alongside outrights, which must be excluded before
any code treats price as an absolute index level.

## What was built (`engine/instruments.py`, plus `instrument_id_to_raw_symbol` in the adapter)

- **`is_outright_symbol` / `classify_instruments`** -- purely syntactic classification (a spread raw
  symbol has a hyphen, e.g. "MNQH0-MNQU0"; an outright doesn't). Verified against the calm-day file:
  produces both classes, all values are one of the two expected labels.
- **`compute_daily_outright_volume`** -- total TRADE size per outright instrument for one day, spread
  instruments excluded.
- **`resolve_front_month_schedule`** -- assigns each day's front-month instrument_id from the *prior*
  day's volume only, never that same day's own volume. This is the real-time-knowable property the
  standing gap requires: on any live trading day, "yesterday's volume leader" is fully known before
  today's session opens, so the assignment introduces no lookahead. The one unavoidable exception is
  the very first day ever supplied to the function (no prior day exists yet), which is documented in
  the code and must never occur mid-corpus, only at a corpus's true start.

## Demonstration (not yet a full-corpus run -- see limitation below)

Ran the resolver over four real, mostly-consecutive January 2020 days:

| Date | Top outright by volume | 2nd | Assigned front month (from prior day) |
|---|---|---|---|
| 2020-01-02 | MNQH0 (169,274) | MNQM0 (56) | MNQH0 |
| 2020-01-03 | MNQH0 (312,648) | MNQM0 (76) | MNQH0 |
| 2020-01-05 (Sun, thin) | MNQH0 (9,580) | MNQM0 (4) | MNQH0 |
| 2020-01-06 | MNQH0 (215,711) | MNQM0 (66) | MNQH0 |

MNQH0 (March 2020) dominates by two to three orders of magnitude over the next quarterly the entire
period, which is exactly the expected real-world liquidity concentration in the active quarterly
contract, and the schedule is stable across the thin Sunday session too. This is a proof that the
mechanism is correct and real-time-knowable, not evidence about roll timing (a roll event, where the
leader flips, would need to be observed near a quarterly expiry to actually test the transition -- not
attempted this session).

## Full-corpus run (update, later session)

The performance limitation above was fixed first: `compute_trade_volume_by_instrument` was added to
`engine/adapters/databento_pre.py` as a documented, narrow exception that scans raw records directly for
this one aggregate (event boundaries are irrelevant to a volume sum), cutting per-file cost from
~20-37s to ~1.8s -- verified to produce identical results before switching. `engine/instruments.py`'s
`compute_daily_outright_volume` now uses this fast path.

`scripts/resolve_front_month_full.py` was then run across all 443 corpus files (backgrounded; took
~6 hours of wall-clock time in practice, mostly due to a multi-hour host-machine suspend mid-run rather
than the computation itself -- CPU time actually consumed was much lower). Result:
`reports/front_month_schedule.json`, **10 roll transitions found**:

| Date | Transition | Assessment |
|---|---|---|
| 2020-03-15 | MNQH0 -> MNQM0 | Real, correctly-timed quarterly roll |
| 2020-04-12 | MNQM0 -> MNQZ0 | **Anomaly** -- see below |
| 2020-04-13 | MNQZ0 -> MNQM0 | Self-corrects the very next day |
| 2020-06-15 | MNQM0 -> MNQU0 | Real, correctly-timed quarterly roll |
| 2020-09-14 | MNQU0 -> MNQZ0 | Real, correctly-timed quarterly roll |
| 2020-12-13 | MNQZ0 -> MNQH1 | Real, correctly-timed quarterly roll |
| 2020-12-27 | MNQH1 -> MNQZ1 | **Anomaly** -- see below |
| 2020-12-28 | MNQZ1 -> MNQH1 | Self-corrects the very next day |
| 2026-01-01 | MNQH1 -> MNQH6 | Corpus-boundary artifact, not a real roll -- see below |
| 2026-03-17 | MNQH6 -> MNQM6 | Real, correctly-timed quarterly roll |

**Six of the ten are the expected quarterly rolls** (H->M->U->Z->H, on the standard ~2020/2026 CME
equity-index calendar, each landing 5-6 days before the corresponding contract's expiry), correctly
timed and each holding stably for the following ~3 months -- direct evidence the volume-rollover rule
works as intended over real data, not just the 4-day demo window from the first pass.

**Two single-day flip anomalies** (2020-04-12/13 and 2020-12-27/28), each immediately self-correcting
the next trading day: both land on a **Sunday** (2020-04-12 and 2020-12-27 are both Sundays, confirmed
programmatically). The Sunday's own assignment is driven by the *preceding trading day's* volume
(Maundy Thursday, April 9, and the Sunday after Christmas's preceding Thursday respectively -- both
lower-activity days around holidays), not by the thin Sunday session itself. Plausible explanation: a
quiet holiday-adjacent weekday can show a real but temporary shift in outright volume distribution
without it reflecting a genuine change in which contract is actually liquid/tradable. **Not fully
root-caused** -- flagged as a known noise source in a pure volume-rollover rule, not silently smoothed
over. A common industry refinement (require the new leader to hold for 2+ consecutive days before
switching) would likely eliminate both without affecting any of the six real rolls, which each persist
for months -- not implemented here, since it wasn't needed to unblock Phase 3, but recorded as the
concrete next step if front-month noise ever becomes practically material.

**A real bug was found and fixed.** `resolve_front_month_schedule` originally had no gap detection: the
corpus jumps directly from 2020-12-31 to 2026-01-01 (RESEARCH_RULES.md 0.20's ~5-year gap), and the function
treated these as adjacent days, so 2026-01-01 silently inherited 2020-12-31's stale, no-longer-valid
instrument_id as its "prior day" reference instead of bootstrapping fresh. Fixed by adding a
`max_gap_days` parameter (default 5): any day whose gap since the previous *supplied* day exceeds this
threshold re-bootstraps from its own same-day volume, exactly like the very first day in the whole list.
Regression-tested (`test_front_month_schedule_rebootstraps_across_a_corpus_gap`,
`test_front_month_schedule_small_gap_still_uses_prior_day`). The existing `reports/
front_month_schedule.json` was corrected via a **targeted patch** (recomputing only 2026-01-01's own
volume directly -- a single fast file read -- rather than re-running the full ~6 hour corpus scan) and
its transitions list regenerated from the corrected schedule; the JSON records this correction inline
(`_correction_note` field).

## Remaining limitations

1. **The two single-day flip anomalies are not fully root-caused** (see above) -- a candidate refinement
   (require 2+ consecutive leading days) is identified but not implemented, since the six real rolls are
   unaffected and nothing downstream currently depends on flip-free daily granularity.
2. **No roll-day trading restriction has been implemented** (RESEARCH_RULES.md 0.19's "no new entries after a
   configured time on roll day") -- that's Phase 8/11 strategy-build work, appropriately out of scope
   here; this report only unblocks *which instrument_id* is the front month at each point, not trading
   behavior around the roll itself.
3. The 2026-01-01 "transition" in the table above is retained in the data (correctly, now pointing at
   the right day and the right instrument on each side) but should never be read as an observed market
   roll -- it is the corpus boundary, and 2021-2025 genuinely do not exist in this project's evidence
   base (RESEARCH_RULES.md 0.20).
