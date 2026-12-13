# Phase 5 — Hypothesis FFFFFF Results: H_EEEEEE's Own Design, With a Shortened (10-Minute) Hold

**Disclosure added 2026-08-27, per RESEARCH_RULES.md 0.7 NOT reopening this frozen result**: this hypothesis's own
decision rule was tested exactly as pre-registered and remains SUPPORTED on its own terms (the idealized
touch-price-entry construction). A later Replay Validation (`reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_
OVERNIGHT_GAP_CORRECTION.md`) found that construction is not realistically executable for 40.8% of its own
trade population (overnight gaps, accounting for 96.7% of the measured profit) — see that report and
`strategies/FFFFFF_prior_day_level_continuation_mnq/STRATEGY_DETAILS.md` before treating this as a tradable
strategy. This is a downstream execution-realism finding, not a re-test or falsification of the hypothesis
below.

**Decision: ★ SUPPORTED ★** — both gates pass decisively, with the validation-block effect actually SLIGHTLY
LARGER than H_EEEEEE's own 30-minute-hold version, despite a 3× shorter time in the market. Self-test passed
cleanly on the first run — no bug.

## Result

**Gate 1 (dev, 2020-2023, n=984)**: mean=+27.8563pt, p=0.0000 — **PASS**, only marginally below H_EEEEEE's
own +28.6804pt at the 30-minute hold.
**Gate 2 (dev materiality floor, 2.0pt)**: comfortably cleared. **PASS.**
**Gate 3 (validation, 2024, genuinely blind, n=214)**: mean=+42.7842pt, p=0.0000 — **PASS**, and slightly
LARGER than H_EEEEEE's own +40.2153pt at the 30-minute hold.

**Overall: ★ SUPPORTED ★**, a third consecutive execution-layer variant on this signal to clear every gate
outright.

## Cutting the hold 3× barely moved the result — this is now the most scalp-compatible design found this session

Stop-hit rate rose only marginally (0.2% dev, 0.5% validation, vs. H_EEEEEE's own 2.6%/0.9% at the longer
30-minute hold — if anything LOWER here, since less time is available for an adverse move to develop before
the position closes). Mean returns are statistically indistinguishable from the 30-minute version in both
blocks. **This confirms, from yet another angle, the characterization's own original finding: the
continuation move is captured almost entirely within the first 10 minutes after the touch** — a materially
different, more genuinely "scalp"-shaped design than every other candidate this project's own scalping-
discovery sub-direction has produced, directly addressing RESEARCH_RULES.md §0.25's own short-holding-period
execution mandate.

## What does not change

H_CCCCCC's, H_DDDDDD's, and H_EEEEEE's own frozen dispositions are unaffected (RESEARCH_RULES.md 0.7/0.22 — a
single-variable isolation, not a re-test). No parameter was adjusted after seeing either gate's result.
**MNQ variant budget: 161 of 175 used, 14 remaining.**

## Session tally in this design line

| Trial | Stop | Hold | Dev mean | Validation mean | Decision |
|---|---|---|---|---|---|
| H_DDDDDD | 1.5×ATR(20) | 30 min | +28.88pt (p=0.0000) | +40.90pt (p=0.0000) | SUPPORTED |
| H_EEEEEE | 0.5×ATR(20) | 30 min | +28.68pt (p=0.0000) | +40.22pt (p=0.0000) | SUPPORTED |
| H_FFFFFF | 0.5×ATR(20) | **10 min** | +27.86pt (p=0.0000) | +42.78pt (p=0.0000) | SUPPORTED |

Three independent execution designs on the identical underlying signal, all SUPPORTED, with remarkably
stable point estimates across a 3× stop-width range and a 3× hold-time range — a genuinely robust result, not
narrowly dependent on one specific parameter choice. Named, distinct future candidates, not pursued in this
same trial (RESEARCH_RULES.md 0.7/0.21): a genuinely fixed, small-point stop (not ATR-scaled); an even shorter hold
(e.g., 5 minutes, matching the characterization's own earliest checkpoint); a magnitude-conditioned
refinement of the touch signal itself.
