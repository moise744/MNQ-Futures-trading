# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis E Results: FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting Decisions)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_E_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block replicates USD/JPY-I remarkably closely; validation block does not reach significance

## Gate 1 — Development block (2008-2016)

36 SEP meetings, mean |2-day reaction| = 0.01215 (≈1.22%). 36 intermeeting decisions, mean |reaction| = 0.00811
(≈0.81%). Difference = +0.00404 (≈40bp), **p=0.0272** — statistically significant, correctly signed, CI =
[+0.00041, +0.00819], entirely above zero.

**Gate 1 PASSES** — and notably, this result is remarkably close to USD/JPY-I's own development-block result
(diff=+0.43pp, p=0.0276) on the identical set of 72 meeting dates, applied to a structurally different pair.

## Gate 2 — Validation block (2017-2020)

15 SEP meetings, mean |reaction| = 0.00694. 16 intermeeting decisions, mean |reaction| = 0.00561. Difference =
+0.00133, **p=0.4024** — correctly signed, but far from significant, CI = [−0.00159, +0.00442], comfortably
containing zero.

**Gate 2 FAILS.**

## Overall: NOT SUPPORTED (Gate 2 required and failed)

## Interpretation — a genuinely informative partial replication, not a simple failure

**This is not a clean rejection of USD/JPY-I's own finding** — the development-block result for EUR/USD is
close in both effect size and statistical strength to USD/JPY's own development-block result on the identical
72 meeting dates, a meaningful, non-trivial replication of the *development-block* effect specifically across
a structurally different pair. What breaks down is the **validation block**, which was already USD/JPY-I's own
weakest link (its own validation CI's lower bound sat right at +0.00009, barely excluding zero — explicitly
flagged as a "genuine fragility concern" in that hypothesis's own results write-up). For EUR/USD, that same
already-fragile validation-block effect falls further, landing well short of significance (p=0.4024 vs.
USD/JPY's own p=0.0448).

**A plausible, disclosed reading**: the underlying mechanism (SEP meetings genuinely carry more new information
than intermeeting decisions, producing a larger average reaction) may be real and does appear to replicate in
the larger, more representative development-block sample — but the specific 2017-2020 validation window (only
31 total meetings across both currencies) may simply be too thin a sample to reliably detect an effect of this
size, especially given USD/JPY's own validation result was already marginal. This is offered as the more
likely explanation than "the mechanism doesn't exist," given the dev-block replication's own closeness — but it
is explicitly not established by this single test, and the pre-registered decision rule (both gates required)
is applied without exception: **NOT SUPPORTED**, stated plainly, not softened because the dev-block result
looks encouraging.

**This tempers, rather than overturns, USD/JPY-I's own SUPPORTED disposition** — that hypothesis's own frozen
result is unaffected by this cross-pair replication attempt (RESEARCH_RULES.md 0.7, a replication check characterizes
a related finding, it does not retroactively change an already-closed one's own disposition). But it does add a
genuinely useful piece of context for reading USD/JPY-I's own result going forward: the effect's own
development-block strength appears to generalize across pairs, while its validation-block strength does not
(at least not yet, given the small samples involved) — worth keeping in mind rather than treating USD/JPY-I's
own validation pass as fully independent confirmation of a robust, cross-market phenomenon.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=5`. **EUR/USD variant budget: 5 of 40 used, 35
remaining.**
