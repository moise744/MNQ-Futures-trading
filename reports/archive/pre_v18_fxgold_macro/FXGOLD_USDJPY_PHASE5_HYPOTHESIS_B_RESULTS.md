# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis B Results: 2-Year Treasury Yield Changes as a Leading Indicator for USD/JPY

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_B_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a clean null on both gates, unlike Hypothesis A's own near-miss pattern

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,338, r=−0.0290, p=0.2572 — **wrong-signed** (predicted positive) and not remotely significant. Secondary
horizons (5-day: r=+0.0297, p=0.1684; 10-day: r=+0.0268, p=0.1456) are correctly signed but weak.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=715, r=+0.0307, p=0.4648 — correctly signed but far from significant. **Gate 2 also FAILS**, unlike
Hypothesis A's own validation-block result.

## Interpretation

Where Hypothesis A (10-year yield, the longer-end/term-premium channel) showed a real, significant,
correctly-signed relationship specifically within the 2022-2024 validation block, this 2-year-yield
(near-term Fed-policy-expectations channel) version shows **no comparable pattern in either block** — weak,
inconsistent, and non-significant throughout. This is a genuinely informative contrast, not merely "another
null": the mechanism reasoning behind Hypothesis B predicted the *short end* should matter most for
carry-trade-relevant capital flows (near-term policy repricing is what actually moves rate-sensitive
positioning), yet empirically the *long end* is the one that showed a real 2022-2024 signal. This suggests
that whatever drove the Hypothesis A effect in 2022-2024 (a period of unusually large, persistent yield moves
across the whole curve, not just a shift in near-term policy expectations) may be more connected to the
long-end's own term-premium/structural content — plausibly investor demand for duration exposure repricing
broadly, or a genuine flight from USD fixed income more broadly — than to the specific near-term-Fed-
expectations story this hypothesis proposed. This is disclosed as an observation, not elevated to a new claim;
no further test is run on this specific comparison in this session (0.7).

## Comparison to Hypothesis A, disclosed explicitly

| | Dev block (2008-2021) | Validation block (2022-2024) |
|---|---|---|
| A (DGS10, 10yr) | r=−0.0009, p=0.9648 (exact null) | r=+0.0922, p=0.0252 (significant, correct sign) |
| B (DGS2, 2yr) | r=−0.0290, p=0.2572 (wrong sign) | r=+0.0307, p=0.4648 (weak, correct sign) |

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=2`. **USD/JPY variant budget: 2 of 40 used, 38
remaining.**
