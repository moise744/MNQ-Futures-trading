# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis AA Results: 10-Year Real Yield (DFII10) vs. Forward GBP/USD Returns

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_AA_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — weak on development, a genuine near-miss on validation, completing a full 6-for-6 directionally-consistent picture across all three pairs and both blocks

## Gate 1 — Development block (2008-2021)

n=3,325 (1-day primary). r=−0.0204, p=0.5024 — correctly signed (predicted negative), but weaker than either
USD/JPY-CC's own (p=0.3276) or EUR/USD-AA's own (p=0.1076) comparable development-block results. Secondary
horizons: 5-day r=−0.0022, p=0.9852 (essentially flat); 10-day r=−0.0250, p=0.3400.

**Gate 1 FAILS**, and this is the weakest of the three pairs' own development-block results.

## Gate 2 — Validation block (2022-2024)

n=709 (1-day primary). r=−0.0895, p=0.1244 — correctly signed, the **largest point estimate of the three
pairs** at this horizon, a genuine near-miss comparable in strength to EUR/USD-AA's own validation result
(p=0.1136). Secondary horizons: 5-day r=+0.0360, p=0.3504 (wrong-signed, not close); 10-day r=−0.0034,
p=0.9284 (essentially flat).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED.**

## Interpretation

**Completes the DFII10-real-yield family with a genuinely notable overall pattern, even though no individual
pair clears this track's own two-gate significance bar**: at the primary 1-day horizon, **all three pairs show
correctly-signed point estimates in BOTH the development and validation blocks — six out of six directionally
consistent results**, a level of cross-pair, cross-block sign agreement this track has not seen in any other
macro-predictor family this session (contrasted directly with the yield-curve-slope, oil, and equity-selloff
families, each of which showed genuine three-way divergences with sign reversals). No single pair's own result
individually clears significance, but the uniform directional consistency across a 3-pair × 2-block × 1-
horizon grid is itself a disclosed, notable observation.

**Per RESEARCH_RULES.md 0.7's discipline, this observation is not elevated into a claim that the hypothesis is
"basically supported"** — the frozen two-gate decision rule is applied exactly as specified, and all three
pairs remain individually NOT SUPPORTED. What this does support is a genuinely well-motivated **future,
properly-powered follow-up**: a pooled cross-pair significance test (following this track's own established
precedent from the FOMC-decision-vs-minutes family's own Hypothesis T, a Stouffer combined-p-value approach)
would have real power to determine whether this consistent-but-individually-underpowered pattern reflects a
genuine, if modest, cross-pair real-yield effect or is itself a chance alignment — named explicitly as a
legitimate next step, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=27`. **GBP/USD variant budget: 27 of 40 used, 13
remaining.**
