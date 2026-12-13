# XAU/USD Phase 5 — Hypothesis H5 Pre-Registration: Yield-Curve-Slope Change vs. Gold Return

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate and data justification (0.3, 0.18)

Phase 1 candidate **#9** (gold vs. nominal yield-curve dynamics), ranked #5 in the Phase 4 queue — the first XAU/USD hypothesis needing data beyond the Dukascopy corpus. **Source**: FRED (Federal Reserve Bank of St. Louis), public `fredgraph.csv` endpoint, no API key or registration required — confirmed reachable this session (HTTP 200 for both series) before committing to it, per 0.18's blocked-data-access protocol; no block occurred, so no report of a blocker is needed. Series: `DGS10` (10-Year Treasury Constant Maturity Rate) and `DGS2` (2-Year), downloaded via `scripts/download_fred_treasury_yields.py` to `data/external_macro/fred_dgs10.csv` / `fred_dgs2.csv`, saved exactly as received (no transformation at download time, same raw/derived separation discipline as the Dukascopy corpus).

**Explicitly not inherited from the MNQ track**: the MNQ track's own yield-curve-slope work was genuinely **inconclusive** (corpus-length-limited, not falsified) — per RESEARCH_RULES.md §1's non-transfer rule, this is a fresh XAU/USD test, and that MNQ result is background context at most, never assumed as evidence either way.

## 2. Mechanism — two competing directions, sign not presupposed (0.7's confirmation-bias check)

The 10Y–2Y Treasury yield-curve slope is a widely used indicator of the market's aggregate expectations about future growth and monetary policy. Two theoretically plausible relationships to gold exist, and this pre-registration does not presuppose which (if either) holds:

- **(a) Flattening-as-hedge-demand**: a flattening/inverting curve historically signals rising recession or policy-easing risk, which should increase demand for gold as a monetary/safe-haven hedge — predicting a **negative** correlation between curve-slope *change* and subsequent gold return (curve flattens → gold rises).
- **(b) Steepening-as-reflation**: a steepening curve can reflect rising inflation expectations/term premium, which also historically supports gold as an inflation hedge — predicting a **positive** correlation (curve steepens → gold rises).

**Named loser (0.6)**: whichever direction the data supports, the proposed counterparty is a rates-market participant who is slow to reprice the curve's own implication for real/inflation-adjusted asset demand — the same general "under-reacting participant" story as H3, applied to a different macro channel. This is stated honestly as a somewhat generic loser story, not as strong as H1/H4's execution-level story — consistent with how RESEARCH_RULES.md 0.6 treats macro-relationship candidates generally.

## 3. Construction — frozen, monthly cadence for direct comparability with H3

To avoid the spurious-regression risk of correlating two persistent, trending *level* series (0.7's curve-fitting/methodology checklist), the test uses the **change** in slope, not its level, mirroring standard practice for this kind of macro-relationship test:

1. `slope[t] = DGS10[t] - DGS2[t]`, daily, forward-filled across the (rare) missing FRED business days.
2. Resampled to calendar month-end.
3. `curve_change[t] = slope[t] - slope[t-1]` (month-over-month change).
4. `gold_holding_return[t] = gold_close[t+1] - gold_close[t]` (next month's gold return, bid-close-based, same construction as H3).
5. Pairs `(curve_change[t], gold_holding_return[t])`, non-overlapping holding windows (same structure as H3).

## 4. Sample period

**2003-05 → 2018-12** (full development block — a macro-relationship mechanism, not liquidity-sensitive, same reasoning as H3's period choice, restated fresh rather than assumed to carry over).

## 5. Statistical test and decision rule — same two-gate structure as H2 (sign-agnostic, per Section 2)

**Gate 1**: `block_bootstrap_correlation(curve_change, gold_holding_return)`, block_size=3, n_bootstrap=2000, seed=0, two-sided, H0: r=0. Per the H4 methodology note (`config/project_config.yaml`), this hypothesis is explicitly **sign-agnostic by design** (Section 2 states two competing, equally plausible directions in advance) — so a two-sided gate is the *correct* choice here, not the H4-style gap; the resulting sign itself is part of the honest reported finding, not a pass/fail criterion.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = sign(correlation) * sign(curve_change[t])`, applied to `gold_holding_return[t]`; mean tested against mean worst-case round-trip spread cost (entry/exit = the two month-end bars' own spread, same worst-case inflation as prior hypotheses).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H5_yield_curve_slope_change"`, phase 5, trial 5 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different curve-slope construction (e.g., 10Y-3M instead of 10Y-2Y), a different cadence, or using the level instead of the change would each be a new, separately-logged variant.
