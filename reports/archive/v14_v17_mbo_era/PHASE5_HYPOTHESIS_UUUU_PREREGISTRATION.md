# MNQ — Phase 5 — Hypothesis UUUU Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the thirteenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 123 of 135 used before this trial, 12 remaining — 11 remaining after this one.
**Per the owner's own explicit direction this round**: a genuinely new mechanism, not a further LLLL execution
variant, and not an MBO-based construction.

---

## 1. Mechanism and motivation

**Asymmetric slope-acceleration momentum — a genuinely fresh mechanism CLASS, deliberately NOT mirrored
between long and short setups, unlike every prior construction tested in this entire family.**

**Disclosed scope-check**: `reports/variant_budget_log.jsonl` was searched for "acceleration," "deceleration,"
and "asymmetric" — no match. This is genuinely untested territory in this project's history.

**Mechanism, sourced from the Kathy Lien Research Foundation corpus's own explicitly-flagged "most
theoretically distinct" construction** (this project's own revision-log entry for it: "a slope-momentum
condition that is explicitly asymmetric between longs and shorts, not mirrored... justified via 'stocks rise
in a staircase, fall in an elevator shaft'"): an uptrend is theorized to progress in discrete, gradual steps —
a genuine pause (deceleration) within an established uptrend is a natural rest before the next step up, not a
warning sign. A downtrend, by contrast, is theorized to be driven more by acute, continuous selling pressure
(margin calls, stop cascades, panic) — an accelerating decline is a sign the selling pressure remains active
and unresolved, not exhausted. **This means the SAME observable (accelerating vs. decelerating short-term
momentum) is predicted to mean opposite things depending on the prevailing trend's own direction** — this is
the genuinely novel claim under test, not merely "does momentum continue" (already tested symmetrically and
repeatedly falsified in this family, e.g. VVV/YYY/CCCC).

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: the specific quantified construction below
(the exact window lengths, the specific first-half/second-half displacement comparison) is independently
specified for this project, not a reproduction of any named BK system's own exact indicator or parameters.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: participants who fade an uptrend's own natural deceleration
(reading a pause as reversal) are the structural losers if the uptrend genuinely resumes; participants who
fade a downtrend's own acceleration (assuming "it's overextended, must bounce") are the structural losers if
panic-driven selling genuinely continues.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Trend window**: 10 bars. Net displacement = `close[i] − close[i−10]`. Trend direction = sign of this
  displacement.
- **Acceleration/deceleration measure**: split the same 10-bar window into two equal 5-bar halves.
  `first_half_move = close[i−5] − close[i−10]`; `second_half_move = close[i] − close[i−5]`.
  **Accelerating** if `|second_half_move| > |first_half_move|`; **decelerating** if `|second_half_move| <
  |first_half_move|`.
- **Signal (asymmetric, the core claim under test)**: a bar qualifies if — **(uptrend AND decelerating)** OR
  **(downtrend AND accelerating)**. No signal in the other two combinations (uptrend+accelerating,
  downtrend+decelerating) — those are explicitly out of scope for this hypothesis, not assumed to behave any
  particular way.
- **Predicted direction**: continuation — the same sign as the established trend direction.
- **Entry**: the next bar's own open.
- **Stop**: the signal bar's own opposite extreme (a small, bar-based stop, matching this family's own
  first-attempt convention for a brand-new signal, e.g. SSS/OOOO — an ATR-widened follow-up remains a
  legitimate, separate future step if this shows a near-miss, not assumed or combined here).
- **Hold**: maximum 10 minutes, matching this family's own established convention.
- **Sample/split**: development block first (2020-2023), validation block (2024) only if both dev gates pass.

## 3. Decision rule (matching this family's own established structure)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean` on the signed trade return, PASS requires p<0.05 AND
correctly signed (positive).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed the 0.5-point materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: identical frozen construction on 2024, PASS
requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.**

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The trend window (10 bars), the acceleration-measure
split (5/5 bars), the asymmetric qualifying-condition logic, the stop, and the hold window are all frozen as
of this document.
