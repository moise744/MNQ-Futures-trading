# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis GG Results: Advanced-Foreign-Economies Dollar Index Momentum

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev correctly signed but weak; validation SIGNIFICANT but WRONG-signed, reinforcing (not extending) the already-documented EUR/USD+GBP/USD validation-block reversal pattern

## Gate 1 — Development block (2008-2021)

n=3,483. Pearson correlation: `dtwexafegs_mom` vs. forward 1-day EUR/USD return.

r=−0.0122, p=0.4727 — correctly signed (predicted negative) but weak, not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=749.

r=+0.0812, **p=0.0264** — **significant AND wrong-signed** — not a weak null, an active reversal.

**Gate 2 FAILS** (wrong-signed despite significance). Overall: **NOT SUPPORTED**.

## Interpretation — reinforces, does not extend, an already-documented cross-pair pattern

**This is genuinely the same qualitative pattern already found in the broad-dollar-index momentum family**
(EUR/USD Hypothesis BB: validation r=+0.1382, p=0.0098, significant and wrong-signed; GBP/USD Hypothesis CC:
validation r=+0.1407, p=0.0249, also significant and wrong-signed) — EUR/USD's own validation-block dollar-
momentum relationship reverses sign and becomes significant, now confirmed using the more precisely G10-
targeted DTWEXAFEGS index as well as the original broad DTWEXBGS index. The reversal's own magnitude is
smaller here (r=+0.0812 vs. +0.1382), consistent with DTWEXAFEGS's own reduced noise from excluding EM
currencies, but the qualitative direction and significance pattern is the same.

**Combined with GBP/USD-GG's own more genuinely ambiguous result** (two near-misses in opposite directions,
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_GG_RESULTS.md`), this DTWEXAFEGS-momentum family does not establish
anything qualitatively new beyond what the DTWEXBGS family already showed — it reinforces the already-
documented EUR/USD-specific validation-block reversal without adding independent new information.

**A USD/JPY replication is deliberately NOT pursued** — the already-established DTWEXBGS-momentum family
result (Hypothesis F, USD/JPY's own validation stayed weak and non-significant, unlike EUR/USD and GBP/USD)
already strongly suggests USD/JPY would not share this pattern with the G10-targeted index either; spending one
of USD/JPY's own critically scarce remaining trials (4 of 40) to confirm an already-strongly-implied null would
not be well-motivated (RESEARCH_RULES.md 0.21).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=33`. **EUR/USD variant budget: 33 of 40 used,
7 remaining.**
