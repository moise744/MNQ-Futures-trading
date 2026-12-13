# XAU/USD Phase 10 — H43/H46 CPCV Path-Stability Check

**Status: pre-registered, frozen before any result is computed.** Direct response to H46's own recommended next
step ("PBO and/or CPCV — neither has been applied to this specific candidate"). Adapts the exact combinatorial
path-stability methodology already used for H_S (`scripts/phase10_hypothesis_s_cpcv_corrected.py`) to this
candidate's own correlation-based construction.

## 1. Purpose

Not a new hypothesis test — a validation-rigor exercise on the already-tested H43/H46 candidate (median-
magnitude-conditioned breakeven-inflation effect). Question: does the strong, replicating correlation found in
H43 (dev block) and H46 (validation block) hold up as a **stable distribution** across combinatorial
sub-samples of the full available period, or does it swing wildly / go negative depending on which sub-period
is examined — exactly the question CPCV is built to answer, and exactly the gap H46 itself identified.

## 2. Construction, fixed in advance

- **Data**: the full combined period this candidate has now been tested on, 2008-01-01 through 2022-12-31 (dev
  + validation blocks together — the 2023+ one-shot holdout remains untouched, consistent with this candidate's
  own already-established discipline).
- **Fixed threshold**: `abs(breakeven_change) > 0.0200` — H44's own dev-block median, carried forward unchanged
  (not re-derived), matching H46's own convention exactly.
- **Partition**: the qualifying (large-move) days, in chronological order, split into **N=8 contiguous groups**
  (matching H_S's own CPCV convention exactly, for methodological consistency across this project's two CPCV
  applications).
- **Combinatorial test paths**: all `C(8,2) = 28` two-group test-set combinations (each path's "test set" is 2
  of the 8 groups; purging is not applicable here in the same label-overlap sense as H_S's 5-day-hold bets,
  since each day's own 1-day-forward return is a non-overlapping observation by construction — stated explicitly
  rather than silently assumed).

## 3. What is reported

The resulting distribution of 28 path-level correlations (and, descriptively, implied edges) — mean, median,
fraction of paths with a positive/significant estimate, and the range. **No new pass/fail decision rule** — this
supplements, and does not replace, H43/H46's own already-applied decision rules, per RESEARCH_RULES.md 0.5's own
"CPCV as a supplementary, never-replacing validation upgrade" standard.

## 4. Variant budget

Not logged against the variant budget — a Phase 10 validation-rigor diagnostic on an already-tested candidate,
matching the precedent of every other CPCV/robustness re-check this project has run (H_S's own CPCV work,
never budget-logged).
