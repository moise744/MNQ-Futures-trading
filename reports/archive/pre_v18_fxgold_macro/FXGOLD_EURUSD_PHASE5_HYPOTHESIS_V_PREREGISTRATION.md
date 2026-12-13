# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis V Pre-Registration: US 10Y-2Y Treasury Yield Curve Slope

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 22 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a direct cross-pair replication of USD/JPY Hypothesis W

USD/JPY Hypothesis W tested the US 10Y-2Y Treasury yield curve slope (`DGS10−DGS2`) as a predictor of forward
USD/JPY returns — a genuinely new construction distinct from Hypotheses A (DGS10 level alone) and B (DGS2
level alone), both already fully closed across all three pairs. USD/JPY-W was NOT SUPPORTED, but showed the
now-familiar dev-fail/validation-pass pattern (the fourth USD/JPY hypothesis to do so), and a useful
decomposition insight: since the slope shares its DGS10 component with Hypothesis A (which showed this same
pattern) while Hypothesis B (DGS2 alone) showed a clean null throughout, USD/JPY-W's own validation-block
signal plausibly traces to the 10-year component specifically, not the curve relationship as a whole.
**EUR/USD has never been tested for this construction.** This hypothesis extends the replication.

**Mechanism, named participant**: identical to USD/JPY-W's own §1 — a widening (steepening) yield curve is
proposed to reflect either reduced near-term Fed-easing expectations, persistent inflation/term-premium
concerns, or improving longer-run growth expectations, all read as dollar-supportive relative to a flattening
or inverting curve. The same disclosed sign ambiguity already stated in USD/JPY-W's own pre-registration
applies here unchanged — this is tested against the data on its own terms, not resolved by assertion.

**Sign, stated in advance**: **negative** — a widening 10yr-2yr spread on day `t` predicts EUR/USD
*depreciation* (dollar strength relative to the euro) on day `t+1`, the mirror-opposite sign from USD/JPY-W's
own positive convention, following the identical quoting-convention flip already established throughout this
track for every other USD-strength-related predictor (e.g., Hypotheses A/B/F/R's own sign flips).

## 2. Construction — frozen, identical to USD/JPY-W except the FX pair and sign

`slope[t] = DGS10[t] − DGS2[t]`. `slope_change[t] = slope[t] − slope[t-1]`. `fwd_return[t+1] =
ln(EURUSD_close[t+1]) − ln(EURUSD_close[t])`, identical target construction to every prior EUR/USD hypothesis
in this track. Same one-day lag, same no-lookahead reasoning. **Statistical tool**:
`block_bootstrap_correlation`, three horizons (1d primary, 5d/10d secondary, reported for transparency, never
acted on within this same round).

## 3. Sample period and split — identical to USD/JPY-W and every prior EUR/USD hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout:
2025-present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block, primary 1d horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**. Gate 2
(validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate
1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_V_yield_curve_slope"`, phase 5, trial 22 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that EUR/USD's own result will match USD/JPY-W's own (NOT SUPPORTED, dev-fail/
validation-pass) — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. Given the already-
observed pattern that USD/JPY-A (DGS10 alone) showed this dev-fail/validation-pass shape while EUR/USD-A
(DGS10 alone, sign-flipped) showed a materially weaker, less decisive pattern (correctly signed both gates but
underpowered throughout, per that hypothesis's own results), no assumption is made about whether EUR/USD-V
will replicate USD/JPY-W's own specific pattern or diverge from it.
