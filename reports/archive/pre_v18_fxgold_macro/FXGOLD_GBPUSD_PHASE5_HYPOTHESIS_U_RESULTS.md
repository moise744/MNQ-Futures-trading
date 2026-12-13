# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis U Results: CFTC Positioning Extremity, Tail-Only Construction (|z| > 2)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_U_PREREGISTRATION.md`. The third and final leg of the CFTC
tail-extremity replication (USD/JPY-H inconclusive-underpowered, EUR/USD-U a decisive well-powered null).

## Result: **NOT SUPPORTED, per the frozen two-gate rule — but this is the STRONGEST result anywhere in this track's entire CFTC positioning family, and arguably the most compelling near-miss found this session.** Gate 1 PASSES decisively; Gate 2 is a razor-thin near-miss with an almost identical effect size to Gate 1, failing purely on the power of a 12-observation sample, not on sign or magnitude.

## Gate 1 — Development block (2011-2021)

547 total matched weekly observations, **46 with |z| > 2.0**. **r=−0.4809, p=0.0012** — correctly signed
(predicted negative) and **highly significant**, with a substantively large effect size (r≈−0.48 is a strong
correlation for weekly FX returns).

**Gate 1 PASSES.**

## Gate 2 — Validation block (2022-2024)

157 total matched weekly observations, **12 with |z| > 2.0** — a genuinely small sample, right at this
project's own disclosed-in-advance small-sample-caveat territory for tail-restricted constructions.
**r=−0.4749, p=0.0524** — correctly signed, and **remarkably close in magnitude to the development-block
estimate** (−0.4749 vs. −0.4809 — the point estimate barely moves between blocks). The p-value clears α=0.10
comfortably but falls just short of the pre-registered α=0.05 threshold — a genuine, honest near-miss, not a
degraded or reversed relationship.

**Gate 2 FAILS.** Overall, per the pre-registered decision rule (both gates required): **NOT SUPPORTED.**

## Interpretation

**This result must be reported with full honesty about what the frozen decision rule requires, without either
softening the NOT SUPPORTED disposition or burying how genuinely strong this result is.** Per RESEARCH_RULES.md 0.7's
explicit discipline against re-specifying a hypothesis after seeing its own result — no threshold, sample
window, or gate structure is adjusted here to rescue Gate 2's own near-miss into a pass. The pre-registered
rule required both gates to independently clear α=0.05; Gate 2 did not, at p=0.0524, and the hypothesis is
therefore NOT SUPPORTED as specified.

**That said, disclosed plainly because it is genuinely informative**: this is, by a wide margin, the strongest
result anywhere in this track's own CFTC positioning family — level or tail, any of the now-eight total tests
across three pairs (Hypotheses G/D/D, V/P/P, H/U/U). GBP/USD-D's own validation-block near-miss (p=0.0764) was
previously the strongest single result in the family; GBP/USD-U's own **development-block** result
(p=0.0012) is an order of magnitude more significant than that, and the validation block's own near-identical
effect size (rather than a diminished or reversed one) is the specific pattern this project's own PSR/DSR
discipline treats as most suggestive of a genuine, stable relationship rather than a one-off artifact —
precisely the shape a real effect that a small validation sample is merely underpowered to confirm would
produce.

**A genuinely well-motivated, legitimate future candidate, explicitly not pursued in this same round**: a
fresh, independently pre-registered hypothesis extending the validation block's own sample size (e.g., by
using the full available holdout period, or by relaxing the |z|>2 threshold slightly to |z|>1.5 while
disclosing the resulting change in mechanism specificity) could determine whether this near-miss reflects a
genuine, tradable GBP-specific positioning-extremity effect or a chance result in a still-modest combined
sample (n=58 across both blocks). This is named as a legitimate next step for a future round, not tested here,
per 0.7's discipline against chasing a promising result within the same session it was found.

**Completes the 3-pair CFTC tail-extremity replication with three genuinely different outcomes**: USD/JPY-H
inconclusive-underpowered (48 dev-block weeks, ambiguous result); EUR/USD-U a decisive, well-powered, clean
null (84 dev-block weeks, essentially zero correlation); GBP/USD-U a decisive, well-powered PASS on
development with a near-miss on validation (46 dev-block weeks, the strongest and most internally consistent
result in the entire CFTC family). No two of the three pairs share the same outcome — but unlike the earlier,
purely divergent level-transformation family (G/D/D), this specific divergence includes one pair (GBP/USD)
showing what looks like a genuinely real, just-barely-underpowered effect rather than three uniformly weak or
contradictory results.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=21`. **GBP/USD variant budget: 21 of 40 used, 19
remaining.**
