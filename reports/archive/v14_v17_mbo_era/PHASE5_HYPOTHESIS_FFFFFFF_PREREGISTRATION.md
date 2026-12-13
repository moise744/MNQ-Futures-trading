# Phase 5 Pre-Registration — Hypothesis FFFFFFF: "Turnaround Tuesday" (Tuesday-Morning-Selloff Afternoon Rebound)

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Sourced from the FX & XAU/USD track's own
Kathy Lien Research Foundation corpus (RESEARCH_RULES.md §0.25 point 1 explicitly authorizes drawing on that
already-complete 262-seed corpus for MNQ hypothesis generation too) — seed #85, "Turnaround Tuesday": a
practitioner-observed day-of-week reversal pattern (Boris Schlossberg), refined across two separate transcript
sessions with a specific stated entry time (~11:00 AM ET) and a claimed multi-decade S&P outperformance study
(unverified secondhand citation, per RESEARCH_RULES.md 0.12's rank-6 treatment). Per §0.25 point 2's explicit mandate,
this trial designs its own genuinely specific, original construction rather than reproducing the source
material's own vague description verbatim.

## 1. Novelty check

A full-text search of every `PHASE5_HYPOTHESIS_*.md` report for "Tuesday" confirms only incidental mentions
(Tuesday used as a control/comparison weekday within general day-of-week analyses — Hypothesis XX's own
Wednesday-effect test, Hypothesis LLLLL's own pre-holiday-detection logic) — no prior MNQ hypothesis has ever
tested a Tuesday-specific, morning-sell-off-conditioned, intraday reversal construction. Genuinely distinct
from Monday-RTH (a different day, an unconditional long, no sell-off condition), Hypothesis JJJJJJ
(late-session trend CONFIRMATION, not reversal, and not day-of-week-specific), and Hypothesis KKKKKK (opening
gap continuation, not a conditional intraday reversal).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

**Disclosed honestly, per this project's own established standard for calendar/day-of-week claims (matching
Hypotheses LLLLL, JJJJJJ, KKKKKK)**: this is a weaker-mechanism practitioner-sourced claim, not a crisply
falsifiable structural story — tested anyway per RESEARCH_RULES.md 0.15's explicit non-auto-rejection of such claims.
**Candidate mechanism**: a Monday-to-Tuesday cluster of negative sentiment/positioning unwind (weekend-news
digestion, a "fresh-week" risk-reduction flow pattern already informally observed elsewhere in this project's
own Monday-RTH research) can produce an over-extended, exhausted Tuesday-morning decline by mid-morning,
followed by a mean-reversion bounce once that flow is exhausted and the session's own institutional
participation deepens toward midday. **Named loser**: a trader who extrapolates a Tuesday-morning decline into
a continued downtrend for the rest of the session, missing a real (if modest) exhaustion-driven reversal
tendency specific to this weekday.

## 3. Construction (frozen)

- **Data**: MNQ 1-minute continuous front-month RTH bars (09:30–16:00 ET). Reuses `build_rth_bars`
  (RESEARCH_RULES.md 0.11).
- **Day filter**: Tuesday only (`trading_date`'s own day-of-week == 1, Monday=0 convention).
- **Morning window**: 09:30–11:00 ET (matching the source's own stated ~11:00 AM ET entry time).
- **Condition**: `morning_return` (price at 11:00 ET minus the day's own RTH open) < 0 — a genuine
  Tuesday-morning decline.
- **Entry**: at the price observed at 11:00 ET, on qualifying Tuesdays only.
- **Target/exit**: the day's own RTH close (16:00 ET).
- **Metric**: `afternoon_return` = RTH close − price at 11:00 ET.
- **Predicted sign**: POSITIVE (a rebound).
- **Test**: `block_bootstrap_mean` (block_size=1, a once-per-Tuesday, non-overlapping event series —
  matching the convention already used for Hypothesis LLLLL's own once-per-qualifying-day construction).
- **Materiality floor**: 2.0pt (this project's own standard RTH-scale directional-trade floor, matching
  Hypotheses AAAAAAA/BBBBBBB).
- **Development block**: 2020-01-01 to 2023-12-31. **Validation block**: 2024-01-01 to 2024-12-31, genuinely
  blind.

## 4. Decision rule (frozen)

- **Gate 1 (dev)**: PASS iff mean `afternoon_return` > 0 AND ≥ 2.0pt (materiality) AND p < 0.05.
- **Gate 2 (validation, reached only if Gate 1 passes)**: PASS iff mean > 0 AND p < 0.05, reported for
  transparency regardless.
- **Overall SUPPORTED** iff both gates pass. No threshold, window, or day filter may be adjusted after seeing
  any result (RESEARCH_RULES.md 0.7/0.20).

## 5. What this does and does not affect

Does not reopen or touch Monday-RTH's own frozen, deployed disposition, nor Hypotheses JJJJJJ's or KKKKKK's
own dispositions (RESEARCH_RULES.md 0.7/0.22 — a genuinely distinct, additive construction). If SUPPORTED, this would
be a raw EDGE-layer finding (RESEARCH_RULES.md 0.2) with an already-genuinely-short (same-day, ~5-hour) holding
period, directly relevant to this track's own standing scalp-execution search goal — licensing but not
performing further execution-layer refinement in this same trial. Logged against the 205-trial MNQ variant
budget (186 of 205 used before this trial).
