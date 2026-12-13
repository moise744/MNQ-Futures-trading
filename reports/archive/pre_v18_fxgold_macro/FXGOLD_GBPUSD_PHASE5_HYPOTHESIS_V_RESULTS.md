# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis V Results: US 10Y-2Y Treasury Yield Curve Slope

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_V_PREREGISTRATION.md`. The third and final leg of the yield-curve-
slope replication (USD/JPY-W, EUR/USD-V, both already closed).

## Result: **NOT SUPPORTED** — a genuinely uninformative, weak null on both gates, completing a 3-pair picture where no two pairs share the same failure shape

## Gate 1 — Development block (2008-2021)

n=3,475. Primary 1-day horizon: **r=−0.0159, p=0.5184** — correctly signed (predicted negative) but weak, far
short of even a genuine near-miss. Secondary horizons show no meaningful signal either (5d, 10d both
wrong-signed, both far from significance).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=741. Primary 1-day horizon: **r=+0.0468, p=0.2336** — wrong-signed, not close to significance. The 5-day
secondary horizon shows a similar wrong-signed magnitude (p=0.2288); the 10-day horizon flips back
correctly-signed but remains far from significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Completes the 3-pair yield-curve-slope replication (USD/JPY-W, EUR/USD-V, GBP/USD-V) with three genuinely
different failure shapes, no two of which agree**:

- **USD/JPY-W**: essentially no development-block signal (p=0.3996), but an independently significant
  validation-block result (p=0.0448) — the track's now-familiar dev-fail/validation-pass pattern, the fourth
  USD/JPY hypothesis to show it.
- **EUR/USD-V**: a genuine, consistently-signed near-miss on development (p=0.1732, corroborated by the
  10-day horizon), reversing sign entirely on validation (p=0.3716) — the opposite emphasis from USD/JPY-W.
- **GBP/USD-V**: weak and uninformative throughout — correctly signed but far from a near-miss on
  development (p=0.5184), wrong-signed on validation (p=0.2336). Neither pair's own pattern is echoed here.

**This three-way divergence is itself the most informative outcome of the replication**: the yield-curve-slope
construction does not show a consistent cross-pair signature of any kind — not a shared pass, not a shared
fail, not even a shared *failure mode*. Combined with the already-disclosed reading that USD/JPY-W's own
validation-block signal likely traces to its shared DGS10 component with Hypothesis A (itself a USD/JPY-
specific pattern not echoed by EUR/USD-A or, by extension, this construction on the other two pairs), GBP/USD's
own genuinely flat result reinforces that whatever drives USD/JPY's own family of yield-related dev-fail/
validation-pass results is specific to that pair, not a general property of Treasury-yield-curve information
content for major USD pairs as a whole.

**No prior hypothesis's own disposition changes as a result of this synthesis** (RESEARCH_RULES.md 0.7 —
cross-hypothesis observation, not a reopening).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=22`. **GBP/USD variant budget: 22 of 40 used, 18
remaining.**
