# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis D Results: CFTC Leveraged-Fund Positioning Extremity (Contrarian Squeeze/Reversal Channel)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_D_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev correctly signed but weak; validation correctly signed, a genuine near-miss

## Gate 1 — Development block (2011-01-01 to 2021-12-31), one-week horizon

n=547 weekly observations, r=−0.0245, p=0.6216 — correctly signed (predicted negative, the contrarian
reversal direction) but weak, not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-01-01 to 2024-12-31), reported for transparency

n=157 weekly observations, r=−0.1269, **p=0.0764** — correctly signed, a genuine near-miss, the strongest
validation-block result across all three pairs' own COT-positioning hypotheses in the theory's own predicted
direction.

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation — completing a genuinely three-way-different cross-pair replication

**This completes the three-leg cross-pair replication of the identical COT-positioning-extremity
construction**, and the three results could not be more different from one another:

| Pair | Dev block | Validation block | Pattern |
|---|---|---|---|
| USD/JPY (G) | r=+0.0027, p=0.9300 (null) | r=+0.0337, p=0.6756 (null) | Clean null, both gates |
| EUR/USD (D) | r=+0.0785, **p=0.0380** (WRONG-signed, significant) | r=+0.0124, p=0.9992 (flat) | Decisive continuation, doesn't replicate |
| GBP/USD (D) | r=−0.0245, p=0.6216 (correctly signed, weak) | r=−0.1269, p=0.0764 (correctly signed, near-miss) | Weak-to-moderate reversal signal, strengthening |

**No two of the three pairs show the same pattern.** USD/JPY shows no detectable relationship at all;
EUR/USD shows a significant relationship in the *opposite* direction from the theory tested; GBP/USD shows the
theory's own predicted direction in both blocks, strengthening (though not reaching significance) in
validation. This three-way heterogeneity is itself the most informative finding from this specific replication
exercise: **the contrarian crowded-positioning mechanism does not behave uniformly across major USD pairs** —
whatever governs the relationship between leveraged-fund positioning and forward returns appears to be
pair-specific (plausibly related to each pair's own distinct participant base, liquidity depth, or dominant
flow type — a speculative, disclosed reading, not established here), not a single general FX-market-wide
regularity.

**Per RESEARCH_RULES.md 0.7, this genuinely interesting cross-pair heterogeneity is disclosed as-is and not chased
into any same-session follow-up** — a properly-powered, dedicated GBP/USD-specific test (a longer available
sample, or a different lag/window) would be a legitimate future candidate given this pair's own comparatively
encouraging (if still non-significant) result, named here rather than pursued immediately.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=4`. **GBP/USD variant budget: 4 of 40 used, 36
remaining.**
