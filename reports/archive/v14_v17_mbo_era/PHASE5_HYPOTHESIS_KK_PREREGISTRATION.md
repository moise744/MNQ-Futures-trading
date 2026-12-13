# Phase 5 — Hypothesis KK: Mechanism Development + Pre-Registration
## H_S Same-Day (Intraday) Harvesting — Does an Intraday Cross Below the Prior Day's VAL Reverse Before the Close?

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Ninth
new MNQ hypothesis under the v17.4-raised 75-trial budget, and the first this continuation to directly address
RESEARCH_RULES.md 0.23's own newly-required MNQ intraday-harvesting research question — not another regime-gated
OHLCV-return predictor in the same shape as CC/DD/EE/FF/GG/HH/II/JJ, a genuinely different construction.

## 0. Why this is a new, distinct hypothesis, not a re-test of H_S or the earlier intraday overlay work

H_S's own frozen signal is defined entirely by the **daily close**: a trading day whose close falls below the
prior day's Value Area Low. This session's earlier intraday-execution work (`PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_INVESTIGATION.md`)
built profit-taking/re-entry overlays *on top of* that already-frozen 5-day hold — the position still carried
overnight exposure on 4 of 5 nights in every case tested. **This candidate is structurally different**: it
asks whether the same underlying informational content (price trading below a stale, low-participation
reference level) produces a *same-day* reaction, detectable and tradable **without ever requiring overnight
exposure at all** — directly testing whether H_S's edge can be harvested via a genuinely intraday translation,
per RESEARCH_RULES.md 0.23 v17.5's own explicit research question for any inherently multi-session mechanism. It uses
a **broader signal population than H_S's own 141 events** (see §3) — not a subset or a re-test of the same
population, a deliberately different, same-day-scoped construction.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Identical causal story to H_S itself (`HYPOTHESIS_S_CONSOLIDATED_STATUS.md`): a session's Value Area represents
where genuine, two-sided participation agreed on fair value; price trading below the prior day's Value Area
Low is an unconfirmed probe, not yet validated by full participation. H_S's own (marginal, corrected) evidence
shows this probe tends to be rejected over the following 5 trading days. This candidate asks the faster,
same-day version of the identical question: **once price first crosses below the prior day's VAL intraday
(a real-time-observable event, known the moment it happens, using only the prior day's already-final VAL and
the current bar's price — no lookahead)**, does it tend to recover before that same day's own close? **Named
loser**: intraday participants who sell/short into the crossing as if it confirms continuation, when the
mechanism's own (marginal) multi-day evidence suggests such probes are more often rejected than confirmed —
tested here at the much faster, same-day timescale a genuinely deployable intraday strategy would need.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16 compatibility check)

- **A-layer (context/mechanism timeframe)**: daily — the prior trading day's own Value Area Low, exactly as
  in H_S, unchanged.
- **B-layer (signal/entry timeframe)**: intraday, 1-minute resolution — the specific bar where price first
  closes below the prior day's VAL, a real-time-observable trigger.
- **C-layer (execution timeframe)**: intraday — position opened at the crossing bar, closed at that same
  day's own final bar (flat by end of day, zero overnight exposure) — a direct, literal test of RESEARCH_RULES.md
  0.23's intraday-only final-deployment requirement, not merely a disclosure exercise.

## 3. Construction (frozen)

- **Corpus**: MNQ 1-minute continuous front-month, 2020-2023 development block, using the now-canonical
  `build_fully_corrected_profile` for the daily VAL reference series.
- **Signal population**: for every trading day `d` (after the first), scan `d`'s own 1-minute bars in order;
  the signal fires at the **first** bar whose close is strictly below the prior trading day's VAL. Days where
  price never crosses below the prior VAL produce no signal (correctly excluded, not treated as a zero).
  **This population is broader than H_S's own 141 signal events** — it includes every day with an intraday
  dip below VAL, whether or not that day's own close ends up below VAL too (H_S's own, narrower, close-based
  definition is a strict subset of this population).
- **Entry**: the crossing bar's own close (long).
- **Exit**: that same trading day's own final 1-minute bar close — **zero overnight exposure by construction**.
- **Target**: `exit_price − entry_price` (a same-day, intraday point return).
- **Bet independence**: one event per trading day maximum (the first crossing only), a mechanical, non-tunable
  restriction; consecutive trading days' own events do not overlap in time by construction (each is fully
  contained within its own day), so no additional non-overlap filter is needed beyond this.
- **Significance test**: `block_bootstrap_mean`, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points (H_S's own established convention, reused for consistency across an
  intraday, same-day horizon — MNQ's own typical RTH range, ~230-245pt per this session's own H_S RTH
  characterization work, comfortably supports meaningful same-day moves at this floor). **Alpha**: 0.05.

## 4. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0`. **NOT SUPPORTED** otherwise.
No trigger definition, exit rule, or threshold will be altered after results are seen.

## 5. What would make this genuinely interesting vs. genuinely uninteresting

A SUPPORTED result would be the first genuine evidence that H_S's own mechanism can be harvested intraday,
directly answering RESEARCH_RULES.md 0.23's own open research question for H_S and potentially unlocking a path to a
final, deployable, intraday-only MNQ strategy built on this mechanism. A NOT SUPPORTED result is still
informative and consistent with, not contradicting, H_S's own (marginal) multi-day evidence — it would suggest
the reversion this mechanism captures genuinely needs more than one session to fully express, exactly the kind
of honest "inherently multi-session, disclosed as a limitation" outcome RESEARCH_RULES.md 0.23 itself explicitly
anticipates and does not penalize.

## 6. Variant budget

Ninth trial under the v17.4-raised 75-trial ceiling (61/75 used before this trial, 14 remaining). Logged as
`hypothesis_id="H_KK_hs_intraday_harvesting_same_day"`, phase 5, once results are computed.
