**⚠ CORRECTED, 2026-08-29**: this result's own reported edge (+42.75pt dev / +55.64pt validation) is
59-61% overnight-gap-driven — see `reports/PHASE10_GGGGGG_FAMILY_OVERNIGHT_GAP_CORRECTION.md`. The
genuinely intraday-only subset (touch_bar>0, excluding the day's first RTH bar) is a clean, uninformative
NULL in both blocks (dev n=273 mean=−0.49pt p=0.89; validation n=65 mean=−2.29pt p=0.70). This does not
reopen GGGGGG's own frozen disposition (RESEARCH_RULES.md 0.7/0.22), which was tested exactly as pre-registered — it
corrects how much of its own headline figure reflects a genuine intraday phenomenon versus an overnight gap.
Read the correction before citing this result's own magnitude.

# Phase 5 — Hypothesis GGGGGG Results: H_CCCCCC's Own Signal, Filtered to Confirmed Touches

**Decision: ★ SUPPORTED ★** — both gates pass decisively, and the effect is materially LARGER than
H_CCCCCC's own already-validated unconditioned edge in both blocks. Self-test passed cleanly on the first
run — no bug.

## Result

**Gate 1 (dev, 2020-2023, n=672)**: mean=+42.7478pt, p=0.0000 — **PASS**. Substantially larger than
H_CCCCCC's own unconditioned dev result (+27.92pt) — the confirmation filter increases the mean edge by
roughly 53%, on two-thirds of the original touch population (n=672 of H_CCCCCC's own n=1,009).

**Gate 2 (validation, 2024, genuinely blind, n=167)**: mean=+55.6392pt, p=0.0000 — **PASS**. Again
substantially larger than H_CCCCCC's own unconditioned validation result (+40.53pt), an increase of roughly
37%, and — matching every prior result in this entire signal family — the validation-block effect is once
again LARGER than dev's own.

**Overall: ★ SUPPORTED ★.** This is now the strongest raw-edge result this project's entire MNQ Scalping
Edge Discovery sub-direction has produced.

## Why this filter matters — the underlying discriminator is extraordinarily strong

The Discovery-phase characterization that motivated this trial found the strongest correlation this project
has ever measured: `r=+0.6841, p=1.9e-172` between the touch bar's own overshoot magnitude and the subsequent
30-minute continuation. The simple, natural, non-fitted `overshoot > 0` split used here cleanly separates a
population carrying essentially NO edge (touches where the same bar closes back at or inside the level: full-
sample mean=−0.89pt, p=0.74) from one carrying a very large, highly reliable edge (touches where the bar
closes beyond the level: full-sample mean=+45.45pt, p=0.0000) — and an even sharper tercile cut showed the
top third of overshoot magnitudes alone averaging +91.92pt at an 85.0% win rate. **H_CCCCCC's own
already-validated unconditioned edge was, in effect, this large confirmed-touch effect diluted by roughly a
third of the population carrying no edge at all.**

## What does not change / natural next steps, not pursued in this same trial (RESEARCH_RULES.md 0.7)

H_CCCCCC's own frozen disposition is unaffected — it remains independently SUPPORTED as a real, if weaker
(unconditioned), finding; this trial is a refinement, not a re-test (RESEARCH_RULES.md 0.22). H_DDDDDD's, H_EEEEEE's,
and H_FFFFFF's own already-executed designs (built on the UNCONDITIONED signal) are similarly unaffected.
**An executed-trade version of this stronger, confirmed-touch-filtered signal** — mirroring the already-
established CCCCCC→DDDDDD/EEEEEE/FFFFFF execution-layer pattern — is a natural, well-motivated next
candidate, not performed in this same trial. So is a tercile-based (rather than binary) magnitude filter, and
a budget-free CPCV/robustness check on this trial's own already-computed dev+validation series, matching the
established convention for a strong new result. **MNQ variant budget: 162 of 175 used, 13 remaining.**
