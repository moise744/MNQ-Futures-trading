# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis EE Results: Weekly Initial Jobless Claims (ICSA) — "Bad News Is Good News" Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed in both blocks but weak, a clean uninformative null

## Gate 1 — Development block (2008-2021)

n=730 ICSA weekly reports. Pearson r=−0.0257, p=0.4885 — correctly signed (predicted negative), far from
significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=155 ICSA weekly reports. Pearson r=−0.0617, p=0.4458 — correctly signed, a somewhat larger point estimate
than development's own, still far from significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A clean, uninformative null in both blocks — no evidence of the "bad news is good news" discount-rate
channel on USD/JPY.** Unlike MNQ Hypothesis PPP's own genuine near-miss on equities (dev r=+0.1553, p=0.0970),
USD/JPY shows a materially weaker relationship with the identical underlying weekly labor-market surprise data
— correctly signed but nowhere near this track's own significance bar at either gate. This is consistent with
MNQ-PPP's own status as an equity-specific (not necessarily FX-transferable) near-miss: labor-market surprises
may move US equity risk premia and Fed-policy expectations in a way that shows up more clearly in equity index
returns than in a single bilateral FX pair's own daily/weekly return, where many other simultaneous drivers
compete for the same short horizon.

**Cross-pair replication (EUR/USD, GBP/USD)** is named as the natural next step to determine whether this null
is USD/JPY-specific or a general property of this predictor on FX, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=31`. **USD/JPY variant budget: 31 of 40 used, 9
remaining.**
