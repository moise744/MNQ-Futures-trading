# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis V Pre-Registration: US 10Y-2Y Treasury Yield Curve Slope

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 22 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the yield-curve-slope replication

USD/JPY Hypothesis W tested the US 10Y-2Y Treasury yield curve slope (`DGS10−DGS2`) and showed the track's
now-familiar dev-fail/validation-pass pattern (the fourth USD/JPY hypothesis to do so), plausibly traceable to
its shared DGS10 component with Hypothesis A. EUR/USD Hypothesis V tested the identical construction and
showed the *opposite* emphasis — a genuine, consistently-signed near-miss on the much larger development
block, followed by a validation block that reversed sign entirely — a materially different failure shape that
did not replicate USD/JPY-W's own pattern. **GBP/USD has never been tested for this construction.** This
hypothesis completes the replication across all three pairs.

**Mechanism, named participant**: identical to USD/JPY-W's and EUR/USD-V's own §1 — a widening (steepening)
yield curve is proposed to reflect either reduced near-term Fed-easing expectations, persistent inflation/
term-premium concerns, or improving longer-run growth expectations, all read as dollar-supportive relative to
a flattening or inverting curve. The same disclosed sign ambiguity already stated in both prior legs' own
pre-registrations applies here unchanged.

**Sign, stated in advance**: **negative** — matching EUR/USD Hypothesis V's own sign (no additional flip
between pairs sharing the same quoting convention). GBP/USD, like EUR/USD, is quoted USD-per-GBP, the inverse
convention from USD/JPY's own JPY-per-USD.

## 2. Construction — frozen, identical to USD/JPY-W and EUR/USD-V except the FX pair

`slope[t] = DGS10[t] − DGS2[t]`. `slope_change[t] = slope[t] − slope[t-1]`. `fwd_return[t+1] =
ln(GBPUSD_close[t+1]) − ln(GBPUSD_close[t])`, identical target construction to every prior GBP/USD hypothesis
in this track. Same one-day lag, same no-lookahead reasoning. **Statistical tool**:
`block_bootstrap_correlation`, three horizons (1d primary, 5d/10d secondary, reported for transparency, never
acted on within this same round).

## 3. Sample period and split — identical to both prior legs and every prior GBP/USD hypothesis (0.19 consistency)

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

`hypothesis_id="FXGOLD_GBPUSD_V_yield_curve_slope"`, phase 5, trial 22 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match either prior leg's own outcome (USD/JPY-W
dev-fail/validation-pass, EUR/USD-V the opposite emphasis) — each pair's own result stands on its own evidence
per RESEARCH_RULES.md 0.12. Given that neither prior leg agreed with the other, no assumption is made about which
pattern (if either) GBP/USD's own result will resemble.
