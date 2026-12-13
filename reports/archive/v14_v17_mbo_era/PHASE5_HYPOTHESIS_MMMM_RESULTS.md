# MNQ — Phase 5 — Hypothesis MMMM Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, and marginally worse than LLLL, not better.

---

## 1. Construction (unchanged from pre-registration)

XXX's own frozen Bollinger-touch reversion signal, reused byte-for-byte, with LLLL's own midpoint-trigger
trail changed from exact breakeven to a small positive offset (25% of the entry-to-midpoint distance) in the
favorable direction. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_MMMM_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 14,149 qualifying sequential trades** — identical sample throughout this signal family.
- **Gate 1 (dev, statistical)**: mean = **+0.4846** points, **p = 0.0010** — correctly signed and cleanly
  significant. **PASS.**
- **Gate 2 (dev, materiality)**: mean falls short of the 0.5-point floor by **0.0154 points** — slightly
  wider miss than LLLL's own 0.0042pt. **FAIL.**
- **Exit-reason breakdown**: stop=41.6% (unchanged, as expected), time=26.8% (unchanged, as expected),
  **time_trail_armed=20.4%** (down from LLLL's own `time_breakeven_armed`=23.8%), **trail_stop=11.3%** (up
  from LLLL's own `breakeven_stop`=7.9%).
- **Trail-triggered rate: 31.7%** — identical to LLLL/KKKK's own midpoint-touch rate, as expected (the
  trigger event itself is unchanged).

**Direct comparison to LLLL, the only variable changed:**

| Trial | Trail level once midpoint reached | Mean edge | p-value | Floor gap |
|---|---|---|---|---|
| LLLL | Breakeven (entry price) | +0.4958pt | 0.0010 | −0.0042pt |
| **MMMM** | **Entry + 25% of entry-to-midpoint distance** | **+0.4846pt** | **0.0010** | **−0.0154pt** |

## 3. Decision

**NOT SUPPORTED, and a genuinely informative negative result, exactly the two-sided trade-off explicitly
disclosed in advance.** The pre-registration named this trade-off before any result was seen: tightening the
trail to a level closer to current price could convert some `time_breakeven_armed`-style favorable-overshoot
trades into earlier stop-outs on an intermediate pullback that a pure breakeven level would have tolerated.
That is precisely what happened — the `time_trail_armed` bucket shrank (23.8%→20.4%) while `trail_stop` grew
(7.9%→11.3%). The individual trades that moved from the first bucket to the second lost more (giving up a
larger favorable continuation) than the trades that stayed in the `trail_stop` bucket gained (a small locked-
in profit instead of exactly zero) — the net effect is a small decline in the overall mean, not an
improvement.

**Interpretation**: LLLL's own exact-breakeven trail level appears to sit closer to a genuinely favorable
point in this specific trade-off than a tighter 25% trail does — pulling the trail in even slightly costs more
in curtailed winners than it gains in rescued reversals. This does not establish that breakeven is the
*optimal* level (a *wider*, not tighter, trail — e.g., beyond the midpoint itself — is an entirely different,
untested direction), but it does rule out the specific "tighten the trail" direction tested here.

**MNQ variant budget: 116 of 135 used, 19 remaining.**
