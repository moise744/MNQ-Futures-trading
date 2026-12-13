# XAU/USD Phase 5 — Hypothesis H6 Pre-Registration: Real-Yield Sensitivity

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate and data

Phase 1 candidate **#1** (real-yield sensitivity), ranked #6 in the Phase 4 queue. **Source**: FRED `DFII10` (10-Year Treasury Inflation-Indexed Security / TIPS constant-maturity real yield), public CSV endpoint, no API key — starts 2003-01-02, fully covering the XAU/USD development block. Downloaded via `scripts/download_fred_treasury_yields.py` (extended this round to include `DFII10`) to `data/external_macro/fred_dfii10.csv`.

## 2. Mechanism and named loser (0.6) — directionally predicted, unlike H2/H5

Gold pays no yield. As the **real** (inflation-adjusted) interest rate available on a safe asset (TIPS) rises, the opportunity cost of holding non-yielding gold rises with it, making gold relatively less attractive — this is one of the most extensively documented gold-macro relationships in the empirical literature (Erb & Harvey and a substantial following body of work). **This mechanism makes a specific directional prediction**: rising real yields → gold underperforms, i.e., a **negative** correlation between real-yield *change* and subsequent gold return. Unlike H2 and H5 (both explicitly sign-agnostic by design), this hypothesis has a clear, well-evidenced directional prior. **Named loser**: momentum-chasing gold longs or duration-mismatched carry positioning who are slow to reprice gold's opportunity cost after a real-yield move.

## 3. Applying the H4 methodology lesson — Gate 1 requires BOTH significance AND the predicted sign

Per the standing note logged after H4 (`config/project_config.yaml`, `xauusd_track.variant_budget.methodology_notes`): a directionally-predicted mechanism's Gate 1 must require the correlation's sign to match the prediction, not significance alone — a two-sided-only gate can technically "pass" on a significant but wrong-signed result, which is not evidence for the stated mechanism. **This pre-registration builds that requirement in from the start**, rather than discovering the gap after seeing results as happened with H4.

## 4. Construction — frozen, monthly cadence, same structure as H5

1. `real_yield_change[t] = DFII10[t] - DFII10[t-1]` (month-over-month change of month-end DFII10, avoiding level-based spurious regression — same discipline as H5).
2. `gold_holding_return[t] = gold_close[t+1] - gold_close[t]` (bid-close-based, non-overlapping monthly holding windows).
3. Pairs `(real_yield_change[t], gold_holding_return[t])`.

## 5. Sample period

**2003-05 → 2018-12** (full development block — a macro-relationship mechanism, not liquidity-sensitive, same class as H3/H5).

## 6. Statistical test and decision rule — directionally gated (the H4 fix, applied)

**Gate 1**: `block_bootstrap_correlation(real_yield_change, gold_holding_return)`, block_size=3, n_bootstrap=2000, seed=0, two-sided p reported in full for transparency — but the **decision** requires both:
- (a) p < 0.05, **and**
- (b) the point-estimate correlation is **negative** (matching the predicted mechanism direction).

If (a) holds but (b) does not (a significant *positive* correlation), the result is reported as **FALSIFIED — wrong-signed** (mechanism not supported; the opposite relationship would be a distinct, unregistered claim, exactly as disclosed for H4), not as a passing Gate 1.

**Gate 2** (only if both (a) and (b) hold): implied rule `trade_side = -sign(real_yield_change[t])` (the mechanism's own predicted direction — mechanically equivalent to `sign(correlation) * sign(real_yield_change[t])` once Gate 1's sign requirement is satisfied, so the same generic formula used in H2/H3/H5 is retained for consistency, not a new construction). Mean of `trade_side * gold_holding_return` tested against mean worst-case round-trip spread cost (same worst-case inflation as prior hypotheses).

- **Gate 1 fails (either p ≥ 0.05, or wrong-signed) → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

## 7. Variant-budget logging

`hypothesis_id="XAU_H6_real_yield_sensitivity"`, phase 5, trial 6 of the declared 50.

## 8. What would make this a new hypothesis rather than a variant (0.19)

A different real-yield tenor (e.g., 5-year TIPS), a different cadence, or using the level instead of the change would each be a new, separately-logged variant.
