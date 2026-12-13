# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis A Results: 10-Year Treasury Yield Changes as a Leading Indicator for USD/JPY

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md` — no parameter, threshold, or construction
detail changed after seeing any result (RESEARCH_RULES.md 0.20). Data audited and verified in
`reports/FXGOLD_USDJPY_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md` before this test ran.

## Result: **NOT SUPPORTED**

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,338, r=−0.0009, p=0.9648 — **essentially exactly zero correlation, not even correctly signed** (predicted
positive). Secondary horizons (5-day: r=+0.0206, p=0.3044; 10-day: r=+0.0183, p=0.3892) are directionally
consistent with the predicted sign but nowhere near significant.

**Gate 1 FAILS** the pre-registered decision rule (α=0.05, one-tailed positive). Per that rule, this alone
makes the hypothesis NOT SUPPORTED — Gate 2 was still run and is reported in full below for transparency, but
does not change the disposition (0.7, 0.20: no gate may be skipped or reinterpreted after the fact).

## Gate 2 — Validation block (2022-2024), reported for transparency, not decisive on its own

n=715, r=+0.0922, p=0.0252 — **correctly signed and independently significant.** Secondary horizons (5-day:
r=+0.0497, p=0.1564; 10-day: r=+0.0611, p=0.0612 — a near-miss) are directionally consistent but weaker.

## Interpretation, stated plainly

The raw-edge relationship this hypothesis proposed — that a rise in the 10-year Treasury yield predicts
USD/JPY appreciation the following day — **does not hold over the full 14-year development block**, which
spans multiple genuinely different rate regimes (2008 GFC/ZIRP, the 2015-2018 hiking cycle, 2020 COVID
emergency cuts). It **does** hold, cleanly and significantly, in the 2022-2024 validation block specifically —
the aggressive post-COVID Fed hiking cycle and its aftermath, a period of unusually large, sustained,
directionally consistent yield moves.

This is a genuinely informative null, not merely "no effect anywhere" — it suggests the mechanism (rate-
differential/carry attractiveness) may be real but **regime-dependent**, plausibly requiring either (a) yield
moves of sufficient magnitude/persistence to actually shift capital flows in a way that dominates other daily
USD/JPY drivers, or (b) some other conditioning variable (volatility regime, central-bank-divergence direction,
risk sentiment) this simple two-variable test does not capture. This pattern — a relationship invisible when
pooled across a long, regime-mixed history but real within a specific high-volatility/high-yield-momentum
subperiod — directly parallels an already-documented pattern on this project's own MNQ track (Hypotheses
WWW/XXX's own CPCV robustness diagnostic found their signal's real information concentrated almost entirely in
2022, `reports/PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md`) and is disclosed here explicitly as a genuine
cross-track structural echo, not treated as evidence for either finding individually (RESEARCH_RULES.md 0.12 — a
pattern noticed on one instrument/track is not inherited as evidence for another).

**Per RESEARCH_RULES.md 0.7's explicit discipline against re-specifying a hypothesis after seeing its own result**,
this NOT SUPPORTED disposition is not adjusted, and no follow-up variant (e.g., a volatility-regime filter, a
different yield magnitude threshold) is tested in this same session merely because Gate 2 looked promising —
any such follow-up would need to be a fresh, explicitly-justified, separately pre-registered hypothesis and
would consume a fresh trial from the budget, exactly as this project's own established precedent already
requires (e.g., MNQ Hypothesis AAAA's own volatility-regime-filter follow-up to WWW/XXX).

## What this does not test

This was a raw-edge test only (RESEARCH_RULES.md 0.2) — no entry timing, no execution modeling, no cost analysis. A
NOT SUPPORTED raw edge means no further signal/entry or Stage 2 work is licensed for this specific construction
(the plain lagged-yield-change relationship, unconditioned on regime).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py` → `reports/fxgold_usdjpy_variant_budget_log.jsonl`,
`trial_id=1`. **USD/JPY variant budget: 1 of 40 used, 39 remaining.**

## A well-motivated, explicitly-named candidate for a future, separately-pre-registered hypothesis

A volatility-regime-conditioned or yield-magnitude-conditioned version of this same rate-differential mechanism
(testing whether the relationship holds specifically during periods of large/sustained yield moves, analogous
to MNQ Hypothesis AAAA's own volatility-regime-filter test of WWW/XXX) is named here as a legitimate future
candidate — **not tested in this session**, since doing so immediately after seeing Gate 2's own promising
result would risk exactly the after-the-fact-threshold-picking RESEARCH_RULES.md 0.7 exists to prevent. If pursued
later, it must be pre-registered fresh, with its own stated conditioning variable and threshold chosen for a
reason independent of this session's own result.
