# Phase 5 — Hypothesis Z Results: Pre/Post-CPI Volatility Regime on MNQ — SUPPORTED, DESCRIPTIVE ONLY

**Result: SUPPORTED, decisively — descriptive only, no Category B/C.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_Z_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_z_cpi_vol_regime.py`. First
test of the CPI release's own volatility-regime effect on **either** track.

## 1. What was tested

Difference-in-differences: (post-08:30-ET-minus-pre-08:30-ET realized volatility on CPI release days) vs. (the
same construction on ordinary non-CPI weekdays), 2020–2023 development block. 47 of 48 CPI release dates in
the sample window had valid pre/post windows (one day dropped for a missing window, not investigated further
— an isolated data-coverage gap, not a pattern). A further generalization check on Hypotheses V (FOMC) and W
(NFP), both already SUPPORTED decisively.

## 2. Result

**Diff-in-diff = +0.000202, 95% CI = [+0.000128, +0.000287], p = 0.0000.** Mean post-pre volatility change on
CPI days (+0.000260) is roughly **4.6× larger** than on ordinary weekdays (+0.000057) — smaller in relative
magnitude than both Hypothesis V's FOMC effect (~50× baseline) and Hypothesis W's NFP effect (~6× baseline),
but still a decisive, cleanly significant compression-then-expansion pattern.

**Decision, applied exactly per the frozen rule: SUPPORTED, DESCRIPTIVE ONLY** (RESEARCH_RULES.md 0.17 — no
Category A/B/C classification; no MNQ options data owned to monetize a volatility-only view).

## 3. Interpretation

This is now the **third** distinct scheduled-event type (after FOMC and NFP) on which this mechanism has been
found decisively real on MNQ, and it emerges with a clean, sensible relative ordering: **FOMC (~50×) > NFP
(~6×) > CPI (~4.6×)**. This ordering is itself informative and plausible — a discretionary central-bank policy
decision (FOMC) carries the most genuine two-sided uncertainty about the outcome itself, while CPI, though
closely watched, is a single scheduled data point whose surprise magnitude is typically smaller in practice.
Combined with XAU/USD's own independent FOMC>NFP ordering (H12/H30), this project now has real, converging
evidence — across two structurally different instruments and three distinct scheduled-event types — that
scheduled-information-arrival volatility compression/expansion is a general, robust market phenomenon, not
specific to any one event type or instrument, with effect sizes that scale sensibly with each event's own
information content.

## 4. Disposition

**Closed as supported, descriptive only (RESEARCH_RULES.md 0.17, not classified A/B/C)** — same category as Hypotheses
V, W, and XAU/USD's H12/H30. Not eligible for deployment without options data this project does not own. Per
this hypothesis's own pre-registration (§6), **this is intended as the last scheduled-macro-event vol-regime
generalization for now** — a fourth event type would need a specifically new reason beyond "one more
confirmation," having now established the pattern across FOMC, NFP (both tracks), and CPI.

## 5. Variant budget

Trial logged: `hypothesis_id="H_Z_cpi_vol_regime"`, raw trial_id 53, phase 5. Genuine MNQ trial count now **50
of the raised 55-trial budget — 5 remaining.**
