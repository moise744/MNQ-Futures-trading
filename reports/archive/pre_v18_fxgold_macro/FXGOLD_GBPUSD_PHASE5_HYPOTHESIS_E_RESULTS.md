# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis E Results: FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting Decisions)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_E_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 strongly significant (the strongest of the three pairs); Gate 2 correctly signed but not significant

## Gate 1 — Development block (2008-2016)

36 SEP meetings, mean |2-day reaction| = 0.01002 (≈1.00%). 36 intermeeting decisions, mean |reaction| = 0.00634
(≈0.63%). Difference = +0.00368 (≈37bp), **p=0.0116** — statistically significant, correctly signed, CI =
[+0.00086, +0.00652], entirely above zero. This is the **strongest** (lowest p-value) of the three pairs'
own development-block results in this family.

**Gate 1 PASSES.**

## Gate 2 — Validation block (2017-2020)

15 SEP meetings, mean |reaction| = 0.00879. 16 intermeeting decisions, mean |reaction| = 0.00718. Difference =
+0.00161, **p=0.4220** — correctly signed, but far from significant, CI = [−0.00214, +0.00572], comfortably
containing zero.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED** per the frozen two-gate decision rule.

## Interpretation — completing the three-pair FOMC meeting-tier replication

**Cross-pair comparison table (all three legs of this replication):**

| Pair | Dev diff / p | Validation diff / p | Disposition |
|---|---|---|---|
| USD/JPY (I) | +0.43pp, **p=0.0276** | +0.26pp, **p=0.0448** | **SUPPORTED** |
| EUR/USD (E) | +0.40pp, **p=0.0272** | +0.13pp, p=0.4024 | NOT SUPPORTED |
| GBP/USD (E) | +0.37pp, **p=0.0116** | +0.16pp, p=0.4220 | NOT SUPPORTED |

**The development-block effect replicates remarkably consistently across all three structurally different
pairs** — every pair's own dev-block difference clusters tightly (37-43bp) and every one clears α=0.05
independently, GBP/USD's own result being the single strongest of the three. This is a genuinely different
picture from every other cross-pair replication attempted in this track (the COT-positioning family showed
three completely different patterns across pairs; the yield/VIX/oil families showed inconsistent, often
wrong-signed results) — here, the underlying mechanism (SEP meetings carry more genuinely new information,
producing larger reactions across USD pairs broadly, not one idiosyncratic pair) shows the most consistent
cross-pair signature this track has found to date, at least in the development block.

**The validation block is where the picture diverges, and only USD/JPY's own result clears significance
there** — and, as already disclosed in USD/JPY-I's own results, even that pass is fragile (CI lower bound
+0.00009, barely above zero). With only 31 meetings available in each pair's own validation block, and the
underlying effect being real but modest in size, it is entirely plausible that all three pairs share a
genuine, generalizable dev-block effect that the validation block is simply underpowered to detect reliably in
every pair, and USD/JPY's own validation "pass" may itself be closer to a coin-flip outcome than a decisive
confirmation. This reading — a real effect, underpowered validation, rather than a real effect only for
USD/JPY specifically — is offered as the most parsimonious interpretation of the full three-pair picture, not
established with certainty by this specific test design.

**USD/JPY-I's own frozen SUPPORTED disposition is unaffected** (RESEARCH_RULES.md 0.7 — this comparison contextualizes,
it does not retroactively change, an already-closed result) — but this three-pair comparison meaningfully
tempers how that SUPPORTED result should be read: less as "USD/JPY uniquely shows this effect" and more as
"all three pairs show a consistent, real development-block effect; only USD/JPY's own validation sample
happened to also clear significance, with a fragile margin." A properly powered, pooled or extended-sample test
(once the FOMC-date pipeline is extended past 2020) would be the natural way to resolve this more decisively —
named as a legitimate future step, not performed here.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=5`. **GBP/USD variant budget: 5 of 40 used, 35
remaining.**
