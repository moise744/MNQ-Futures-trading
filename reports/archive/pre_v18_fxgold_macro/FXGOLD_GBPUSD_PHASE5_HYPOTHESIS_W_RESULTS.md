# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis W Results: US Presidential Election-Year Seasonality

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_W_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — the strongest development-block lean of the three pairs in this family, but validation reverses sign and lands far from significance

## Gate 1 — Development block (2008-2021)

Election-year days: n=1,246 (4 distinct years: 2008, 2012, 2016, 2020), mean=−0.000328. Non-election-year
days: n=3,104, mean=+0.000007. **Difference (election − non-election): −0.000335, p=0.1188** — **correctly
signed** (predicted negative) but not significant.

**Gate 1 FAILS** — a genuine near-miss, not a decisive rejection, and the strongest development-block point
estimate of the three pairs tested in this family.

## Gate 2 — Validation block (2022-2024)

Election-year days: n=308 (1 distinct year: 2024), mean=−0.000056. Non-election-year days: n=622,
mean=−0.000097. **Difference (election − non-election): +0.000041, p=0.8684** — **wrong-signed**, and far from
significant, on the disclosed small single-year sample.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A completed three-pair picture with three genuinely different failure shapes, no two agreeing** — matching
this track's own recurring pattern for calendar/seasonal candidates (already documented for the turn-of-month
and Monday day-of-week families):

- **USD/JPY-X**: development-block WRONG-signed (p=0.3908), validation correctly signed but essentially exactly
  zero (p=0.9724).
- **EUR/USD-W**: development-block WRONG-signed and even flatter (p=0.5844), validation correctly signed but
  far from significant (p=0.5816).
- **GBP/USD-W**: development-block correctly signed, the strongest lean of the three pairs (p=0.1188, a genuine
  near-miss), but validation reverses sign entirely (p=0.8684).

**No pair shows a consistent, cross-block-stable signal for election-year seasonality.** GBP/USD's own
development-block near-miss is the most encouraging single number in this family, but its own validation-block
reversal is exactly the kind of instability this track's decision rule exists to catch — a Gate 1 near-miss
alone, absent Gate 2 corroboration, is not treated as evidence (RESEARCH_RULES.md 0.7's discipline against rescuing an
underpowered dev result with a hopeful reading of a small, contradicting validation sample). **This closes the
election-year-seasonality family across all three pairs — none supported, and the pattern of results itself
(three distinct failure shapes) reinforces this track's broader finding that most calendar/seasonal candidates
sourced from the Kathy Lien corpus do not hold up under this project's own two-gate discipline.**

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=23`. **GBP/USD variant budget: 23 of 40 used, 17
remaining.**
