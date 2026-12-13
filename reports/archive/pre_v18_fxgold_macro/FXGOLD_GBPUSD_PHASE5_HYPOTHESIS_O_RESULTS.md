# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis O Results: 2-Year Treasury Yield vs. Forward GBP/USD Returns

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_O_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block wrong-signed and weak, but validation is independently SIGNIFICANT and correctly signed, the same dev-fail/validation-pass shape already extensively documented for USD/JPY

## Gate 1 — Development block (2008-2021)

n=3,325. Primary 1-day horizon: **r=+0.0296, p=0.1912** — **wrong-signed** (predicted negative) and weak, not
close to significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=709. Primary 1-day horizon: **r=−0.1098, p=0.0124** — correctly signed and **independently significant**,
clearing α=0.05 on its own terms. Secondary horizons (5d, 10d) are correctly signed but not significant.

**Gate 2 technically PASSES on its own**, but per the pre-registered decision rule, **both gates are required —
Gate 1's own failure makes the overall result NOT SUPPORTED**, not decisive, exactly as this track's own
established discipline requires (RESEARCH_RULES.md 0.7 — a later gate passing does not retroactively rescue an earlier
gate's failure).

## Interpretation

**This is the same "dev-fails/validation-passes" pattern already extensively documented in this track for
USD/JPY** (Hypotheses A, D, and E all showed a wrong-signed-or-null development block followed by an
independently significant validation-block result) — but this is the **first time this exact shape has
appeared for GBP/USD specifically**, and the first time it has appeared for the 2-year-yield/near-term-Fed-
expectations channel on any pair (USD/JPY-B and EUR/USD-B both showed clean, unremarkable nulls on both blocks
for this same channel).

A budget-free diagnostic already run for USD/JPY (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`)
confirmed 2022-2024 as a genuine statistical outlier specifically in USD/JPY's own price-return history (93rd
percentile trend magnitude, 88th percentile volatility, among 217 overlapping 3-year windows across
2008-2024). **Whether an analogous regime-anomaly diagnostic would find 2022-2024 similarly extreme in GBP/USD's
own history is not established here** — this result is disclosed as a genuinely new, pair-specific instance of
the broader dev-fail/validation-pass pattern this track keeps encountering, not assumed to share the identical
cause as the already-diagnosed USD/JPY case. A parallel GBP/USD-specific regime-characterization diagnostic
(mirroring the already-completed USD/JPY one) is named as a legitimate, budget-free future step if this
specific result is ever revisited, not performed this round (RESEARCH_RULES.md 0.7).

**Distinct from USD/JPY-B and EUR/USD-B's own clean nulls for this identical channel**, GBP/USD's own version
shows genuine cross-block instability rather than a uniformly weak or absent relationship — a materially
different, and arguably more interesting, failure shape, even though the overall disposition remains NOT
SUPPORTED under this track's own frozen two-gate rule.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=15`. **GBP/USD variant budget: 15 of 40 used, 25
remaining.**
