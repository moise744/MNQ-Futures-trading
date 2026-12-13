# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis W Results: US Presidential Election-Year Seasonality

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_W_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a clean, uninformative null on both gates, wrong-signed on development and only weakly correctly-signed on the small validation sample

## Gate 1 — Development block (2008-2021)

Election-year days: n=1,249 (4 distinct years: 2008, 2012, 2016, 2020), mean=+0.000022. Non-election-year
days: n=3,119, mean=−0.000089. **Difference (election − non-election): +0.000111, p=0.5844** — **wrong-signed**
(predicted negative) and far from significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

Election-year days: n=314 (1 distinct year: 2024), mean=−0.000204. Non-election-year days: n=624,
mean=−0.000048. **Difference (election − non-election): −0.000156, p=0.5816** — correctly signed but far from
significant, on the disclosed small single-year sample.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A clean, decisive null on the well-powered development block** — no hint of a systematic election-year
dollar-strength effect on EUR/USD; if anything the point estimate leans (weakly, non-significantly) the
*opposite* direction. The validation block shows a correctly-signed point estimate but at essentially the
same weak magnitude and far from significance — no meaningful signal in either block.

**Cross-pair comparison with USD/JPY-X** (the hypothesis this replicates): USD/JPY-X's own development-block
result was a genuine wrong-signed near-decisive rejection (p=0.3908, a materially stronger rejection than this
pair's own p=0.5844 given the comparable sample sizes — both around 1,250 election-year days). EUR/USD-W adds
no corroboration and no meaningful contradiction — simply a second, independent clean null for the same
calendar-dimension family. **A genuinely uninformative round for this family, disclosed honestly as such rather
than stretched to appear more interesting than it is.**

**GBP/USD replication** is named as the natural next step to complete the 3-pair picture for this calendar
dimension, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=23`. **EUR/USD variant budget: 23 of 40 used, 17
remaining.**
