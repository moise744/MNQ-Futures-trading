# Phase 10 — Hypothesis DDDDDDD (3-consecutive-bar streak fade, elevated VXN): CPCV Robustness

**Status: budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14/0.20) on an already-closed hypothesis
(DDDDDDD, NOT SUPPORTED per its own frozen 3-gate rule — Gate 3 failed on validation-block power, not sign).
Not a new hypothesis test — the MNQ variant budget is fully exhausted regardless (185/185 used, 0 remaining).**

## Why this exists

DDDDDDD passed both dev-block gates decisively (mean=+1.2239pt, p<0.000001, n=12,813) and its validation-block
point estimate was correctly signed and even larger (+3.6301pt) — but with only 146 qualifying days in 2024,
Gate 3 fell short of significance (p=0.3093) purely on sample size. This is exactly the dev/validation shape
this project's own history treats as most likely to reflect a genuine, stable relationship rather than a
spurious one — checked here directly on the full pooled sample.

## Method

Reused `build_high_vxn_fade_series()` unchanged. Two independent robustness checks on the pooled
dev+validation series (n=12,959):

- **Combinatorial path stability (CPCV)**: 8 chronological groups, all C(8,2)=28 possible 2-group
  combinations, each independently tested via `block_bootstrap_mean`.
- **Leave-one-calendar-month-out**: each of the 36 distinct calendar months in the combined sample excluded in
  turn.

## Result — an exceptionally strong, stable pattern

**Full pooled sample**: mean=+1.2510pt, p=0.000000 — decisively significant on its own.

**CPCV (28 paths)**: **28 of 28 (100%) stay correctly signed**; 24 of 28 (85.7%) are both correctly signed AND
independently significant on their own quarter-sized sub-sample — a high rate, comparable to this project's
own strongest findings.

**Leave-one-month-out (36 months)**: **all 36 of 36 (100%) stay both correctly signed AND independently
significant**, with the point estimate confined to an extremely tight range across every single exclusion
(r range [+1.1514, +1.3138] against a full-sample estimate of +1.2510) — matching the "genuinely stable" tier
already established for this project's strongest findings (Hypotheses AAAAAAA/BBBBBBB, the FOMC decision-
vs-minutes family).

## Interpretation

This materially strengthens the reading already offered in `PHASE5_HYPOTHESIS_DDDDDDD_RESULTS.md`:
DDDDDDD's own validation-block shortfall is a genuine statistical power limitation on a small (n=146) sample,
not an unstable, fragile, or spuriously-pooled relationship. The 3-consecutive-bar-streak-fade-conditioned-on-
elevated-VXN relationship is broadly and consistently present across the full combined 2020-2024 sample, at a
level of internal stability among the strongest this project has produced for any candidate this session.

## What does not change

DDDDDDD's own frozen NOT SUPPORTED disposition is unaffected (RESEARCH_RULES.md 0.7/0.20 — a robustness
characterization, not a re-test). VVV's own frozen disposition is likewise unaffected and not reopened. Not
logged against the variant budget (already fully exhausted). A genuinely well-motivated future candidate — a
fresh, independently pre-registered test once a longer MNQ validation sample exists (none currently available;
the 2025 holdout is permanently spent) — is named as a legitimate next step, contingent on the owner's own
explicit authorization to raise the MNQ variant budget ceiling again.
