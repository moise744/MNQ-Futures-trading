# Phase 5 — Hypothesis MMMMMMM Results: NOT SUPPORTED — Highly Significant but Below the Materiality Floor, a Genuinely Different Failure Shape

**Frozen pre-registration**: `reports/PHASE5_HYPOTHESIS_MMMMMMM_PREREGISTRATION.md`. Nothing in this construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_mmmmmmm_kkkkkkk_9min_hold.py`.

| Gate | Block | n | mean pts | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2020-2023) | 7,190 | +0.4391 | 0.0020 | **PASS** (highly significant) |
| 2 | Dev materiality floor | 7,190 | +0.4391 | — | **FAIL** (short of 0.5pt by 0.0609pt) |
| 3 | Validation | — | — | — | Not reached (Gate 2 already failed) |

**Overall: NOT SUPPORTED**, per the frozen decision rule — validation correctly never touched.

## Interpretation — a genuinely different failure shape from KKKKKKK's own

A shorter hold period (9 minutes vs. KKKKKKK's own 10) shortens the same-signal lockout window, allowing more trades to fire per day — n=7,190 here, materially larger than KKKKKKK's own 4,748 (a ~51% increase from just one fewer minute of lockout, since a shorter hold "frees up" the detector sooner after each trade). **This is the honest, correctly-implemented population, matching KKKKKKK's own established convention (lockout scales with the hold period itself) — not the artificially uniform-lockout population used in the earlier Discovery-phase sweep**, which is why this formal test's own numbers differ somewhat from the sweep's own preliminary figures (sweep: n=4,702, mean=+0.4303pt; formal: n=7,190, mean=+0.4391pt) despite both using the identical 9-minute hold.

The larger, more statistically powerful sample here (p=0.0020, stronger significance than KKKKKKK's own original p=0.0000-level dev pass, in relative terms far from the 0.05 bar) comes with a smaller PER-TRADE mean (+0.44pt vs. KKKKKKK's own +0.62pt at 10 minutes) — a classic large-n/small-effect profile, the mirror image of KKKKKKK's own smaller-n/larger-effect one. The shorter hold trades smaller average price moves, as expected (less time for the reversion to develop), and this specific implementation's own materiality shortfall is decisive, not a near-miss (0.0609pt short, versus e.g. XXX's own 0.007pt miss).

## What this closes

This closes the 9-minute-hold variant of KKKKKKK's own signal, the global optimum identified by the full 1-to-30-minute grid sweep (v17.472). Per RESEARCH_RULES.md 0.7, having now exhaustively searched the entire grid once and formally tested its own single best point, **no further hold-period variant of this specific signal is pursued** — a second attempt at a different point in the same already-searched grid would be exactly the post-hoc parameter chasing this discipline exists to prevent. KKKKKKK's own original 10-minute-hold construction remains the strongest, most representative version of this signal family tested to date (the only one to clear both dev gates decisively AND retain a correctly-signed, non-collapsing validation result).

## Disposition

NOT SUPPORTED. Does not reopen KKKKKKK's own frozen disposition (RESEARCH_RULES.md 0.22). **MNQ variant budget: 194 of 205 used, 11 remaining.**
