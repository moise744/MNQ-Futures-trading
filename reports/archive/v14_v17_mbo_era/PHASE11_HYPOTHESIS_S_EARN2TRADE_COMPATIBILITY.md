# Phase 11 — Hypothesis S vs. Earn2Trade GAU50: Dual-Disclosure Compatibility Check

**⚠ CRITICAL CORRECTION, 2026-08-14 — this document's own headline recommendation is now WRONG and must not be
acted on as written.** Found during a full strategies/ re-audit. This report's own §"Interpretation" below
recommends the **naive stop** as "structurally far more compatible" with a daily-loss-limited prop account —
but the naive stop is now known (per the 2026-08-13 Sunday/holiday session-boundary correction) to be **NET
LOSING overall** (`STRATEGY_DETAILS.md` §3a: −469.75pt total, 15.6% win rate, a 22-trade losing streak) and is
explicitly **no longer a candidate design at all**, for any account type — its favorable-looking prop-
compatibility numbers below are for a strategy that loses money before any prop-firm rule is even considered.
**Every figure in the table below also predates the Sunday-bug correction** (worst ATR trade shown as
$1,537.24; the corrected figure is $1,881.50 — see `STRATEGY_DETAILS.md` §5 for the current, correct ATR-only
comparison). **The only remaining live question this report could inform — is the ATR stop (the sole viable
design) compatible with Earn2Trade GAU50 — is already answered, correctly, in `STRATEGY_DETAILS.md` §5: no, a
single worst-case trade (171% of the daily limit) would breach it outright.** This document is preserved as
historical record of the reasoning process, not as current guidance — do not select a stop design based on
anything below this banner.

**Not a new statistical test.** Applies RESEARCH_RULES.md §0.1/§0.14's dual-disclosure requirement — reporting a
candidate's dollar risk as a plain percentage of the named Stage 3 candidate's two binding constraints, for
context alongside personal-account sizing — to H_S specifically, now that its two engineered stop designs
(`PHASE8_HYPOTHESIS_S_STRATEGY_ENGINEERING.md`, `PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`) give concrete
dollar figures to check. Earn2Trade GAU50's two constraints (both stated in RESEARCH_RULES.md §0.1/§0.14, pending their
own fresh review before being relied on operationally): **$1,100 daily loss limit** and **$2,000 EOD trailing
drawdown**.

## Result

| | Naive stop | ATR stop (2.0×14d) |
|---|---|---|
| Median stop distance | 51.25 pts ($102.50) | 450.81 pts ($901.62) |
| Worst historical single trade | 285.50 pts ($571.00) | 768.62 pts ($1,537.24) |
| Median risk as % of $1,100 daily limit | 9.3% | **82.0%** |
| Worst-trade risk as % of $1,100 daily limit | 51.9% | **139.7% — exceeds the entire daily limit** |
| Worst-trade risk as % of $2,000 trailing drawdown | 28.6% | 76.9% |

**No fixed pass/fail threshold applies to these percentages** (RESEARCH_RULES.md §0.1's dual-disclosure requirement is
explicit that a prop account's real constraint is a per-day and cumulative-trailing budget shared across an
entire sequence of trades, not a single-trade formula) — but the ATR stop's own numbers are stark enough to
state plainly: **its median risk alone would consume over 80% of a single day's entire allowed loss, and its
worst historical trade would exceed the daily limit outright if that loss materialized within one trading
day** (a real possibility, since the stop can trigger on any of the 5 holding days). The naive stop is
meaningfully more compatible on every measure — its worst historical trade stays within the daily limit with
room to spare, and consumes under a third of the total trailing drawdown budget.

## Interpretation

This does not reverse or override the Phase 8 finding that the ATR stop performs better, risk-adjusted, than
the naive stop in the abstract (`PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`) — both remain legitimately
validated, head-to-head-tested candidates, and this is disclosure, not a new gate (per RESEARCH_RULES.md §0.1's
explicit instruction). What it does provide: a concrete, environment-specific reason that **if Earn2Trade
(or a similarly daily-loss-limited prop vehicle) is the intended Stage 3 path, the naive stop is structurally
far more compatible with that environment's actual rules**, independent of which stop is statistically
"better" on an unconstrained account. This is choosing between two already-mechanism-derived, already-tested
stop designs based on real environmental fit — not tightening either stop arbitrarily below what the mechanism
itself implies, which RESEARCH_RULES.md §0.1 continues to prohibit.

**If a personal, non-daily-loss-limited account (e.g., the IB candidate, §0.9) is the intended path instead**,
this specific compatibility concern does not apply — the ATR stop's meaningfully better risk-adjusted
performance would be the more relevant consideration there, subject only to the ~$50K capital requirement
already disclosed.

## Disposition

Diagnostic, not logged against the variant budget. This is genuine Stage 3 groundwork per RESEARCH_RULES.md §0.14's
Stage 2→3 branch point — it does not select a final deployment vehicle (that decision remains explicitly
open, per the framework's own directionality principle: capital/vehicle selection follows validation, never
precedes or shapes it) but gives the eventual decision-maker a concrete, mechanism-specific number rather than
an abstract capital estimate alone.
