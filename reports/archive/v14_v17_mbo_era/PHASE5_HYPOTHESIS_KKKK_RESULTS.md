# MNQ — Phase 5 — Hypothesis KKKK Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, and materially WORSE than the signal it modified.
**Trial:** the second hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).

---

## 1. Construction (unchanged from pre-registration)

XXX's own frozen Bollinger-touch reversion signal (1-minute, 20-period 2×std bands, 1.5×ATR(20) stop), reused
byte-for-byte, with a single isolated change: an early exit at the band's own rolling midpoint if price
returns there before the stop or the unchanged 10-minute clock. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_KKKK_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 14,149 qualifying sequential trades** — identical sample to WWW/XXX (same signal, same entry
  population; only the exit rule differs).
- **Gate 1 (dev, statistical)**: mean = **+0.1817** points, **p = 0.1900** — correctly signed but **not
  significant**. **FAIL.**
- **Gate 2 (dev, materiality)**: mean (+0.1817) falls well short of the 0.5-point floor. **FAIL.**
- **Exit-reason breakdown**: stop=41.6%, midpoint=31.7%, time=26.8% — the midpoint target is genuinely being
  reached often (nearly a third of all trades), so this is not a case of the new exit condition rarely firing.
- **Gate 3 (validation)**: not reached — both dev gates failed, so per the frozen pre-registration the 2024
  validation block was correctly never touched.

**Direct comparison to the signal this hypothesis modified, everything else held constant:**

| Trial | Exit rule | Mean edge | p-value | Materiality floor |
|---|---|---|---|---|
| WWW | Fixed 10-min time exit, tight bar-extreme stop | +0.259pt | 0.0010 | short |
| XXX | Fixed 10-min time exit, 1.5×ATR(20) stop | +0.493pt | 0.0030 | short by 0.007pt |
| **KKKK** | **Midpoint-or-10-min, 1.5×ATR(20) stop** | **+0.1817pt** | **0.1900** | **short by 0.32pt** |

## 3. Decision

**NOT SUPPORTED — and a materially worse result than XXX, not an improvement.** The mean edge collapsed to
roughly a third of XXX's own near-miss, and the result is no longer even statistically significant (p=0.19 vs
XXX's own p=0.003). Adding the mechanism-derived midpoint exit made this specific signal's own economic
capture *worse*, not better.

**Interpretation, disclosed honestly (RESEARCH_RULES.md 0.7)**: this is a genuinely informative negative finding, not
merely an uninformative miss. The most direct reading of the exit-reason breakdown: 31.7% of all trades now
exit at the midpoint — meaning a substantial share of trades that, under XXX's own fixed-clock design, would
have been given the remaining minutes to potentially **overshoot past the mean** (a real, well-documented
property of genuine mean-reversion moves, which frequently continue through the reference level rather than
stopping exactly at it) are instead being closed out the instant price first touches the mean, capturing only
a fraction of the move XXX's own clock-based exit was inadvertently allowing to develop further. **The
band's own midpoint is evidently not the trade's own true, complete target — it is closer to the trade's own
halfway point.** This directly falsifies the specific mechanism-derived-exit hypothesis as constructed here;
it does not establish that *no* improved exit exists for this signal (e.g., a target set some distance
*beyond* the midpoint, or a partial scale-out at the midpoint with the remainder held to the original 10-minute
clock, are both distinct, untested constructions) — but with the MNQ variant budget now down to its final
trial, no further isolated-exit-variant is being tested this round.

## 4. What this closes out

Combined with WWW→XXX (stop-width) and now XXX→KKKK (exit/target design), this signal has now had **every**
major execution-layer dimension this project's own RESEARCH_RULES.md §0.2 calls for tested in isolation at least once:
stop width (WWW→XXX, helped, still short) and exit/target design (XXX→KKKK, hurt). Neither isolated change
converts this family's own single closest near-miss into a validated, cost-clearing edge. This is disclosed
as the honest state of this specific signal, not a reason to declare the underlying reversion-at-extension
mechanism itself dead (RESEARCH_RULES.md 0.21 — deprioritization, not proof of impossibility) — but no further
untested, well-motivated variant of it is currently in hand.

**MNQ variant budget: 114 of 115 used, 1 remaining.**
