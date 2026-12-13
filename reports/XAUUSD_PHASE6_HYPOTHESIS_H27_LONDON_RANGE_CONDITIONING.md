# XAU/USD Phase 6 — Hypothesis H27 Regime Conditioning: London-Session-Range-Conditioned PM Fix Pre-Drift

**Track:** XAU/USD. **Phase:** 6 (Regime/Condition Discovery) — a regime-conditioning follow-up on the already-
established Category B finding H27 (LBMA PM Gold Fix pre-fix drift, real but ~10× short of cost), directly
analogous to how H14 successfully conditioned H2 (found the effect concentrates in large-Asian-move days,
roughly doubling in magnitude). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 0. Why this candidate, honestly

H27 found a genuine, decisive pre-fix drift (mean +0.1866pt, p=0.0000) but roughly 10× too small to clear
round-trip spread cost. The natural next question, matching this project's own established regime-discovery
pattern (H14 on H2): does the effect concentrate in a specific, mechanism-motivated subset of days, potentially
large enough there to matter economically, even if the pooled average does not? This is Stage 2/Phase 6
regime-conditioning on an already-validated finding, not a new mechanism search — and, following H14's own
precedent, is expected to be informative regardless of outcome (either it concentrates, sharpening the
mechanism's own story, or it doesn't, and the pooled H27 result is confirmed as genuinely diffuse).

## 1. Mechanism for the conditioning variable

The PM Gold Fix pre-drift mechanism (H27 §1) is a concentrated-order-flow/price-impact story: the more genuine
trading activity concentrates into the pre-fix window, the larger the resulting price-impact drift should be,
all else equal. A natural, directly-observable proxy for "how much genuine activity is happening that day" is
the London session's own trading range up to the pre-fix window (03:00–14:30 ET) — a wider range indicates a
more active, higher-participation day, on which the fix's own concentrated flow should have more fuel to move
price further; a narrow-range, quiet day should show a correspondingly smaller effect.

## 2. Construction — frozen, no parameter search, reusing H27's exact sample and pre-fix-drift definition

**Data and sample**: identical to H27 — 2004-01-01 to 2015-03-19 (pre-reform), `signed_edge_return` (the
14:30→15:00 ET short-the-move construction) for every valid day, computed exactly as in
`scripts/xauusd_phase5_h27_pm_fix_predrift.py`.

**Conditioning variable**: `london_range[day] = high(03:00-14:30 ET) - low(03:00-14:30 ET)` — the London
session's own trading range up to (not including) the pre-fix window itself, no lookahead.

**Split**: median split on `london_range`, computed using the FULL sample's own distribution (a descriptive
split on an already-fixed historical sample, not a rolling/causal split — appropriate here since this is
Phase 6 regime discovery on an already-closed historical sample, not a live signal being computed in real
time, matching H14's own median-split convention).

## 3. Statistical test and decision rule

**Primary check**: `signed_edge_return` mean and significance (`block_bootstrap_mean`, matching H27's own
convention) computed **separately** for the above-median-range half and the below-median-range half.

**Decision, descriptive/diagnostic in nature (Phase 6, not a new Phase 5 Gate 1/2 structure)**:
- If the above-median-range half's mean signed_edge_return is both individually significant (p<0.05) AND
  exceeds H27's own worst-case round-trip cost estimate (1.8689pt), this is reported as a genuine,
  economically meaningful concentration — informative for future strategy engineering, not itself a new
  Category C classification without its own full re-validation.
- Otherwise, reported honestly as either "concentrates but still short of cost" or "no meaningful
  concentration found," matching H14's own honest-reporting precedent (H14's own conditioning roughly doubled
  H2's effect but remained short of cost, and was reported as exactly that, not oversold).

**DSR check mandatory**, against the full cumulative trial population (35 trials once logged) — though, per
H14's own precedent, a regime-conditioning follow-up's DSR is reported for completeness and disclosure, not as
a new independent edge claim distinct from H27's own already-established DSR-failed status.

## 4. Variant budget

1 trial (a genuine Phase 6 follow-up, logged exactly like H14 and H23 were). `hypothesis_id=
"XAU_H35_h27_london_range_conditioning"`, phase 6, trial 35 of the declared 50 — 15 remain after this one.

## 5. What would make this a new hypothesis rather than a variant (0.19)

A different range-window definition, a different split point (tercile instead of median), or conditioning on a
different variable (e.g. day-of-week, or proximity to month-end) would each be a new, separately-logged
variant — not pursued here without a fresh, independent justification.
