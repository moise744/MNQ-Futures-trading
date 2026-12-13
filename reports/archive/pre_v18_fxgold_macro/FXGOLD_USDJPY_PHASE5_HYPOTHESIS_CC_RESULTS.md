# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis CC Results: 10-Year Real Yield (DFII10) vs. Forward USD/JPY Returns

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_CC_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed throughout but far from significance on the primary horizon in both blocks; a genuine 5-day near-miss on development

## Gate 1 — Development block (2008-2021)

n=3,338 (1-day primary). r=+0.0246, p=0.3276 — correctly signed (predicted positive), far from significance.
Secondary horizons: 5-day r=+0.0465, p=0.0860 (a genuine near-miss); 10-day r=+0.0137, p=0.5992.

**Gate 1 FAILS** on the pre-registered primary horizon.

## Gate 2 — Validation block (2022-2024)

n=715 (1-day primary). r=+0.0602, p=0.1472 — correctly signed, a somewhat larger point estimate than
development's own, still not significant. Secondary horizons: 5-day r=+0.0177, p=0.5948; 10-day r=+0.0410,
p=0.1612.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A weak but directionally consistent null across every horizon in both blocks** — DFII10's own real-yield
change never comes close to significance at the pre-registered 1-day primary horizon, though it is never
wrong-signed either, and shows a genuine near-miss at the 5-day horizon in development (p=0.0860). This is a
materially different, more benign failure shape than the already-closed nominal-yield family (Hypothesis A
showed an essentially exact-zero development-block null, r=−0.0009; Hypothesis B a clean null throughout) —
real yields show a small, consistently-directioned lean that nominal yields did not, though not one that
clears this track's own significance bar at any horizon tested.

**Per RESEARCH_RULES.md 0.7's discipline against re-specifying after seeing a result**, the 5-day near-miss is
disclosed and not promoted to primary in this same round. A genuinely fresh, independently pre-registered
5-day-primary version of this hypothesis is named as a legitimate future candidate, not tested here.

**Cross-pair replication (EUR/USD, GBP/USD)** is also named as the natural next step to determine whether this
weak, directionally-consistent pattern generalizes, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=29`. **USD/JPY variant budget: 29 of 40 used, 11
remaining.**
