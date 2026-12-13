# Phase 5 Pre-Registration — Hypothesis KKKKKK

**Opening gap continuation: does MNQ continue, not revert, when the RTH open (09:30 ET) is already beyond the prior trading day's own RTH high or low, using the ACTUAL, realistically achievable open price as entry?**

Pre-registered 2026-08-27, before any result on this exact construction is computed. Directly motivated by
`reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md` (§6), which found H_FFFFFF's own
entire measured edge is overwhelmingly driven by overnight-gap "touches" that are not realistically tradable
under H_FFFFFF's own theoretical-level-entry assumption, but flagged the underlying gap-continuation phenomenon
itself as a genuinely distinct, separately plausible, not-yet-tested candidate — **this hypothesis is that
fresh test, using a realistic entry (the actual RTH open price) instead of the theoretical level, per RESEARCH_RULES.md
0.7's discipline against re-labeling an already-closed result.**

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

A confirmed overnight (Globex) gap through yesterday's own RTH high or low represents new information or
positioning pressure strong enough to move price beyond a level where a real concentration of resting orders
was already known to sit (yesterday's own session extreme). Once RTH liquidity and price discovery resume at
09:30, this genuinely new information continues to be digested and the move tends to extend, rather than
reverse — a different, and mechanistically distinct, claim from Hypothesis NN's own already-closed "overnight
gaps tend to partially fill" reversion mechanism (NN's own predictor is any non-zero overnight gap, unconditioned
on any specific level; NN predicts partial reversion; NN found NOT SUPPORTED, p=0.38, a well-powered null).
Named loser: a trader who sees an opening gap through a well-known reference level and assumes it is
"overextended" or "due to fade," fighting a move that this mechanism argues is more likely to continue given
the specific, level-crossing nature of the gap.

## 2. Novelty check (RESEARCH_RULES.md 0.22 — confirmed genuinely new)

Checked directly against `reports/PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`/`_RESULTS.md` (the only prior
MNQ gap-related hypothesis, confirmed via full-corpus grep) and found clearly distinct on three independent
dimensions: (1) NN's predictor is any non-zero overnight gap; this hypothesis's predictor requires the gap to
specifically cross yesterday's own RTH high or low — a materially more restrictive, level-anchored condition,
tied to the same resting-order-concentration mechanism RESEARCH_RULES.md 0.6 already uses for H_CCCCCC/DDDDDD/EEEEEE/
FFFFFF, not a generic gap-size claim. (2) NN predicts partial reversion (gap-fill); this hypothesis predicts
continuation — the opposite direction. (3) NN uses a 60-minute post-open horizon; this hypothesis uses a
10-minute horizon, matching H_FFFFFF's own convention for direct comparability against the already-known
(now-corrected) result. Also distinct from H_CCCCCC/DDDDDD/EEEEEE/FFFFFF/GGGGGG/HHHHHH/IIIIII themselves: all
seven use the theoretical level price as the entry; this hypothesis uses the realistically achievable RTH open
price instead — a fundamentally different execution assumption, not a parameter tweak of an already-closed
construction (0.19).

## 3. Construction — frozen before any result is seen

- **Levels**: `prior_high[d]`/`prior_low[d]`, reused unchanged from `scripts/prior_day_high_low_reversion_
  evidence_gathering.py::build_daily_levels` (the prior completed RTH session's own high/low).
- **Signal**: on trading day `d`, let `rth_open[d]` be the actual opening price of the day's first RTH bar.
  - If `rth_open[d] > prior_high[d]`: a qualifying **gap-up-through-resistance** day, direction = +1 (long).
  - If `rth_open[d] < prior_low[d]`: a qualifying **gap-down-through-support** day, direction = −1 (short).
  - Otherwise: no signal that day (excluded from the sample — this is the large majority of days, matching
    this project's own already-established finding that only ~40% of days see this specific condition).
- **Entry**: at `rth_open[d]` itself — the actual, already-realized opening print, requiring no confirmation
  delay and no assumption about an order resting at a level the market has already passed.
- **Target**: `forward_move[d]` = close of the RTH bar 10 minutes after the open, minus `rth_open[d]`.
  `aligned_move[d]` = `direction × forward_move[d]` (positive = continuation in the gap's own direction).
- **No stop, no execution layer** at this stage — per RESEARCH_RULES.md 0.2's explicit sequencing rule ("the raw edge
  must be tested and shown credible before entry-mechanism research begins"), this is a raw-edge test only.
  A stop/execution-layer design is a legitimate, separate, later research question if this hypothesis is
  SUPPORTED — not conflated with the raw-edge test here.
- **Sample**: one observation per qualifying trading day (bets, not overlapping bars, per RESEARCH_RULES.md 0.5).

## 4. Decision gates — frozen before Gate 3 is examined

**Gate 1 (dev block, 2020–2023)**: one-sample t-test on `aligned_move` across all qualifying days. Must be
correctly signed (positive) and clear p<0.05.

**Gate 2 (dev block, economic materiality)**: mean `aligned_move` must clear this project's own standard 2.0pt
materiality floor.

**Gate 3 (validation block, 2024, genuinely blind as of this pre-registration)**: on the identical, frozen
construction (no threshold or window re-derived from validation data), `aligned_move` must be correctly signed
AND clear p<0.05, independently of the dev-block result.

**Overall disposition**: SUPPORTED only if all three gates pass. Per RESEARCH_RULES.md 0.7, no window, horizon, or
level definition will be adjusted after this pre-registration is written, regardless of the Gate 1/2/3 outcome.

## 5. Disclosed context, stated honestly in advance

This is directly informed by an already-observed pattern in a RELATED but methodologically DIFFERENT
construction: `PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md`'s own overnight-gap subset
(n=489, dev+validation pooled), measured using the theoretical LEVEL as the entry price (not the realistic
open), showed mean=+72.33pt, p=0.0000, 79.6% win rate over the identical 10-minute horizon. This hypothesis
exists specifically because that number is not a realistic estimate of what a trade entered at the actual open
would achieve — the level-vs-actual-open gap itself represents an already-realized price move that a real
entry could not capture. Whether a genuine, smaller, but still real and tradable continuation edge survives
once the entry is repriced to what is actually achievable is the entire question this hypothesis answers — no
particular outcome is assumed in either direction.

## 6. Data and script

`scripts/phase5_hypothesis_kkkkkk_opening_gap_continuation_mnq.py`, reusing `build_daily_levels` and
`build_rth_bars` unchanged. Trial to be logged as `H_KKKKKK_opening_gap_continuation_mnq` in
`reports/variant_budget_log.jsonl`. MNQ variant budget before this trial: 165 of 175 used, 10 remaining.
