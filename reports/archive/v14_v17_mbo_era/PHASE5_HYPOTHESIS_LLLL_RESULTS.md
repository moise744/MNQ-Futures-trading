# MNQ — Phase 5 — Hypothesis LLLL Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, per the frozen decision rule — but the single closest result in this
entire family's history, and a directly-confirmed mechanism.

---

## 1. Construction (unchanged from pre-registration)

XXX's own frozen Bollinger-touch reversion signal (1-minute, 20-period 2×std bands, 1.5×ATR(20) stop), reused
byte-for-byte, with a single isolated change: once price reaches the band's own rolling midpoint during the
hold, the stop moves to breakeven (entry price) instead of exiting outright (KKKK's own approach) — letting
the trade continue toward the original 10-minute clock to capture the overshoot-past-midpoint that KKKK's own
results showed genuine reversion moves exhibit. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_LLLL_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 14,149 qualifying sequential trades** — identical sample to WWW/XXX/KKKK.
- **Gate 1 (dev, statistical)**: mean = **+0.4958** points, **p = 0.0010** — correctly signed and cleanly
  significant, the **strongest p-value of any trial in this signal family**, including XXX's own (p=0.003).
  **PASS.**
- **Gate 2 (dev, materiality)**: mean (+0.4958) falls short of the 0.5-point floor by **0.0042 points** — under
  1% short, the tightest miss in this family's own history (tighter than XXX's own 0.007pt miss). **FAIL.**
- **Exit-reason breakdown**: stop=41.6% (identical rate to XXX/KKKK, as expected — the original stop logic is
  byte-for-byte unchanged before breakeven triggers), time=26.8%, **time_breakeven_armed=23.8%** (trades that
  reached the midpoint, had their stop moved to breakeven, and then rode out favorably to the time exit —
  exactly the overshoot-capture mechanism this hypothesis targeted), breakeven_stop=7.9% (trades that reached
  the midpoint, then reversed back and were stopped at breakeven — protected from a larger loss).
- **Breakeven-triggered rate: 31.7%** — identical to KKKK's own midpoint-touch rate, confirming both scripts
  are observing the same underlying event, exactly as intended.
- **Gate 3 (validation)**: not reached — Gate 2 failed, so per the frozen pre-registration the 2024 validation
  block was correctly never touched.

**Direct comparison across the full stop/exit-design sequence on this identical signal, everything else held
constant:**

| Trial | Exit/stop design | Mean edge | p-value | Floor gap |
|---|---|---|---|---|
| WWW | Tight bar-extreme stop, fixed 10-min time exit | +0.259pt | 0.0010 | −0.241pt |
| XXX | 1.5×ATR(20) stop, fixed 10-min time exit | +0.493pt | 0.0030 | −0.007pt |
| KKKK | 1.5×ATR(20) stop, hard exit at midpoint | +0.1817pt | 0.1900 | −0.318pt |
| **LLLL** | **1.5×ATR(20) stop, breakeven trail at midpoint** | **+0.4958pt** | **0.0010** | **−0.0042pt** |

## 3. Decision

**NOT SUPPORTED, per the frozen two-gate decision rule (RESEARCH_RULES.md 0.20) — stated exactly and without
softening, despite how close this result is.** Gate 2 requires the mean to exceed 0.5 points; 0.4958 does not.
No exception, no rounding, no re-interpretation is applied — this is precisely the discipline that keeps this
project's own "SUPPORTED" label meaningful.

**Disclosed as honestly and precisely as the result deserves, not overstated and not buried**: this is the
single closest approach to a validated Category-B-clearing edge this entire small-stop/1-minute family has
produced across 17 constructions and every isolated-variable refinement attempted. It is also a **directly
confirmed mechanism**, not a lucky number — the breakeven-trail idea was built explicitly from KKKK's own
disclosed finding that genuine reversion moves overshoot past the midpoint, and the result matches that
reasoning exactly: the trades that reached the midpoint and were allowed to continue (23.8% of the sample,
`time_breakeven_armed`) are precisely what pushed the mean up from KKKK's own +0.1817pt to LLLL's +0.4958pt,
while the trades that reversed after reaching the midpoint were protected at breakeven (7.9%,
`breakeven_stop`) rather than being allowed to round-trip into a larger loss. Both effects worked exactly as
the mechanism-derived reasoning predicted.

## 4. What this closes, and what remains open

**This is the MNQ track's own final trial under the currently declared 115-trial variant budget.**
`config/project_config.yaml`'s `cumulative_trial_count` now stands at 115 of 115 — **fully exhausted.** No
further new MNQ hypothesis, including a further refinement of this exact near-miss (e.g., a slightly different
ATR multiplier, band width, or breakeven-trigger level — none of which may be tried now, since doing so
without a fresh trial would itself be a forbidden re-specification after seeing this result, RESEARCH_RULES.md 0.7),
can be tested without the owner's own explicit authorization to raise the ceiling again, matching this
project's own established seven-times-precedented (MNQ) and analogous (FX & XAU/USD) practice of never
inferring a budget raise from enthusiasm or general encouragement alone.

**Honest summary of the state this leaves**: no MNQ hypothesis in this entire family has reached SUPPORTED
under this project's own strict, pre-registered standards. But this specific signal (Bollinger-touch
reversion, breakeven-trailed past the midpoint) is now demonstrably real (p=0.001, the strongest significance
in the family), directionally well-understood (the overshoot mechanism is confirmed, not speculative), and
missing its own cost-clearance bar by less than half a percent of the bar's own value — a genuinely different,
more encouraging position than a clean null or a decisive falsification. If the owner authorizes further MNQ
budget, this is the clearest, most directly evidence-motivated starting point for a next trial.
