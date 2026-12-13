# Phase 5 Pre-Registration — Hypothesis MMMMMM

**Session-level "inside day" containment predicts next session's own breakout-direction continuation — a
genuinely new session-timescale mechanism, inspired by (not copied from) the Kathy Lien corpus (RESEARCH_RULES.md
0.25), distinct from every already-closed volatility-forecasting AND directional construction on this
project's MNQ track.**

Pre-registered 2026-08-28, before the validation block (2024) is examined in any form by the formal script.
Gate 1's dev-block figure below was already observed during budget-free Discovery-phase evidence-gathering
(`scripts/inside_day_breakout_direction_evidence_gathering.py`), explicitly permitted under RESEARCH_RULES.md 0.20 —
every rule and threshold below is frozen before 2024 is touched by this hypothesis for the first time.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

Sourced from the Kathy Lien Research Foundation corpus (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_
STUDY.md`, seed #262): "when one session's range is entirely contained within the prior session's range, the
next session is predicted to break outside that combined range." Per RESEARCH_RULES.md 0.25's explicit originality
mandate, this is not a reimplementation of that seed's own (undetailed) claim — it independently specifies
and tests a DIRECTIONAL, continuation-flavored version: an inside day (today's RTH high/low fully contained
within yesterday's) reflects a genuine, session-level order-flow equilibrium — neither side has been able to
extend the prior day's own range. This concentrates resting stop orders symmetrically just beyond both edges
of the combined 2-day range. Whichever side is touched first on the following (breakout) session mechanically
triggers a cascade of stop-order execution in that direction; because this is a genuine liquidity/order-flow
event, not an information update, it plausibly persists for the remainder of that same session rather than
immediately reversing. Named loser: a trader fading the first clean break out of a 2-day consolidation range,
assuming exhaustion, when the break itself is a liquidity event that tends to keep running that same session.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

**Explicitly, carefully checked against the two nearest prior constructions, per this project's own recently
reinforced discipline of verifying novelty via full search, not assumption** (see `feedback_verify_novelty_
via_full_search.md`, and the LLLLLL correction earlier this same day):
- **H_AAAAA** (MNQ's own trailing RTH range → forward RTH range, ★ SUPPORTED ★): tests range MAGNITUDE
  persistence — a general "big days tend to follow big days" relationship, using the raw trailing range level
  as a continuous predictor. This hypothesis tests a specific STRUCTURAL signature (full containment within
  the immediately preceding day, a discrete yes/no event, not a continuous level) and a DIRECTIONAL, not
  magnitude, target (which way the subsequent breakout goes and whether it persists) — genuinely distinct in
  both predictor type and target variable.
- `scripts/inside_bar_breakout_evidence_gathering.py` (closed at Discovery, clean null): tests a single
  **1-minute bar** contained within the immediately preceding 1-minute bar — an intraday microstructure-scale
  pattern, closed with r=+0.0001, p=0.997 essentially exactly zero. This hypothesis tests full **RTH sessions**
  (whole trading days) contained within the prior session — a three-orders-of-magnitude-longer timescale and a
  different mechanism class entirely (multi-day order-flow equilibrium vs. single-bar noise). Confirmed via
  grep across `reports/variant_budget_log.jsonl` for "inside day"/"inside_day"/"containment" — zero prior
  formal trials.

## 3. Construction — frozen, unchanged from the Discovery-phase script

- Daily RTH OHLC computed from the canonical 1-minute corpus (`build_rth_bars`).
- **Inside day**: day `N`'s own RTH high ≤ day `N-1`'s RTH high AND day `N`'s RTH low ≥ day `N-1`'s RTH low.
- **Combined range**: day `N-1`'s own high and low (the containing day's own range, since day `N` is inside
  it by construction).
- **Breakout day** (`N+1`): scanned bar-by-bar in RTH time order for the first touch of either the combined
  high or combined low. `direction = +1` if the high is touched first, `-1` if the low is touched first (a
  same-bar double-touch is broken by whichever extreme is further from that bar's own open); days touching
  neither are excluded (no qualifying breakout occurred).
- **Target**: the breakout day's own RTH close-to-open return.
- **Aligned move**: `direction × target` — the quantity whose mean is tested.
- **Predicted sign**: positive (continuation in the first-touched breakout direction persists for the rest of
  that same session).

## 4. Decision gates — frozen before Gate 2 is examined

**Gate 1 (dev block, 2020–2023, already observed during Discovery per RESEARCH_RULES.md 0.20)**: mean `aligned_move`
must be correctly signed (positive) and clear this project's own standard 2.0-point materiality floor, with
`block_bootstrap_mean` (block_size=5, matching this session's own convention for a modest-sized, plausibly
weakly-autocorrelated sequential-event sample) giving p<0.05.
- Already observed via a naive one-sample t-test during Discovery: n=81, mean=+29.8302pt, win rate 66.7%,
  t-test p=0.0783 (a genuine near-miss, not yet re-computed with the project's own standard bootstrap tool —
  that computation is performed fresh by the formal script below, not assumed to match the t-test exactly).

**Gate 2 (validation block, 2024, genuinely blind as of this pre-registration)**: on the frozen construction
above, the same `block_bootstrap_mean` test on 2024's own qualifying sequences must be correctly signed
(positive), clear the 2.0-point materiality floor, and give p<0.05, independently of the dev-block result.

**Overall disposition**: SUPPORTED only if both gates pass. Per RESEARCH_RULES.md 0.7, no threshold, window, or
tie-break rule will be adjusted after this pre-registration is written, regardless of the Gate 1/Gate 2
outcome.

## 5. Disclosed context, stated honestly in advance

The Discovery-phase year-by-year breakdown (already observed, per 0.20) shows a genuinely mixed, not
uniformly clean, picture: 2020 (n=24, mean=+56.90pt, p=0.017) and 2021 (n=19, mean=+70.76pt, p=0.005) are both
individually significant and strongly positive; 2023 (n=25, mean=+33.15pt, p=0.167) is correctly signed but
not significant on its own; **2022 (n=13, mean=−86.35pt, p=0.258) is wrong-signed**, though on the smallest
and least powered of the four dev sub-samples. This is disclosed explicitly as a genuine, not-explained-away
weakness — 3 of 4 years correctly signed (2 of those individually significant) is a reasonably encouraging,
but not unanimous, pattern. The qualifying-event count is modest by construction (an inside day is a discrete,
relatively rare event, ~20/year on average) — Gate 1/Gate 2 sample sizes are correspondingly smaller than most
continuous-predictor hypotheses this session, a structural, disclosed property of this specific construction,
not a design flaw.

## 6. Data and script

`scripts/phase5_hypothesis_mmmmmm_inside_day_breakout_continuation.py`, reusing `build_rth_bars` (already
verified throughout this session) and the inside-day/breakout-direction detection logic verified via a
dedicated synthetic self-test in the Discovery-phase script, ported unchanged. Trial to be logged as
`H_MMMMMM_inside_day_breakout_continuation_mnq` in `reports/variant_budget_log.jsonl`. MNQ variant budget
before this trial: 167 of 175 used, 8 remaining.
