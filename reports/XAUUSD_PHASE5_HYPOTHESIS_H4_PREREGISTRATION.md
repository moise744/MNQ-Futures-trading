# XAU/USD Phase 5 — Hypothesis H4 Pre-Registration: Large-Move Reversion (Price-Magnitude, Not Spread)

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen, per the same discipline as H1–H3. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate

Phase 1 candidate **#14** (intraday mean-reversion after large directional moves), ranked #4 in the Phase 4 queue.

## 2. Mechanism and named loser (0.6) — distinct from H1, not a re-test

H1 (falsified) tested reversion conditioned on **spread widening** (a liquidity-regime signal). H4 is a genuinely different, non-redundant mechanism: reversion conditioned on **price-move magnitude itself**, independent of spread. A 1-minute return that is a large outlier relative to recent local volatility is more likely to reflect a **transitory order-flow imbalance** (an aggressive liquidity-taking burst, a stop cascade) than genuine new information — real information arrivals are comparatively rare at 1-minute granularity relative to how often large moves occur from order-flow pressure alone. This connects to the classical transitory-price-impact / bid-ask-bounce literature (e.g., Roll 1984 and its descendants): a large trade's price impact has both a permanent (information) and transitory (liquidity) component, and the transitory component should partially unwind once normal two-sided liquidity returns. **Named loser**: the aggressive liquidity-taker whose own large order pushed price past its post-move fair level, and momentum-chasers who extend the move immediately afterward without distinguishing information-driven from liquidity-driven moves.

## 3. Price construction and data (0.3)

Bid-close-based OHLC throughout.

## 4. Sample period — same as H1, same justification

**2008-01-01 → 2018-12-31.** This is a liquidity/microstructure-flavored mechanism, same category as H1 — 2003–2007 excluded for the same Phase-2-measured-flat-bar-elevation reason.

## 5. Signal construction — frozen, no parameter search

1. `r[t] = log(close[t] / close[t-1])` — 1-minute log return.
2. Trailing baseline: rolling standard deviation of `r` over the trailing 60 minutes (`r[t-60]` to `r[t-1]`, strictly causal, shifted to exclude bar `t` itself).
3. **Large-move event**: `|r[t]| >= 4.0 * trailing_baseline_std[t]`. `4.0` (standard deviations) is a stated, round, pre-chosen threshold — a conventional "extreme outlier" bound in the return-based literature, not fit to this data. (Deliberately a different kind of threshold from H1's 3.0× *spread-median* multiplier — these are different underlying quantities, not the same parameter reused; no comparison between the two numbers is implied.)
4. **Side**: contrarian to the move's own direction: `side = -sign(r[t])`.
5. **Bet-independence enforcement**: identical discipline to H1 — a candidate event is dropped if it falls within the primary horizon of an already-accepted event.

## 6. Horizons — primary horizon differs from H1, justified by mechanism (0.16)

H1's 30-minute primary horizon was chosen because a **spread/liquidity regime** can plausibly persist for tens of minutes. H4's proposed mechanism — **transitory price impact from a single large liquidity-taking event** — is understood in the microstructure literature to resolve much faster, often within a few minutes even at coarser-than-tick resolution. **Primary horizon: 5 minutes.** Secondary/context horizons: 15, 30, 60 minutes (reported, never substituted for the primary in the decision rule).

## 7. Statistical test and decision rule — same two-gate structure as H1

**Gate 1**: `block_bootstrap_mean` of the signed markout at the primary (5-minute) horizon, block_size=5, n_bootstrap=2000, seed=0, two-sided vs. null=0.

**Gate 2** (only if Gate 1 passes): mean signed markout vs. mean worst-case round-trip spread cost (entry = event bar spread, exit = event bar + 5 minutes spread, same worst-case inflation as H1: best-case × (1 + 1.0)).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

## 8. Variant-budget logging

`hypothesis_id="XAU_H4_large_move_reversion"`, phase 5, trial 4 of the declared 50.

## 9. What would make this a new hypothesis rather than a variant (0.19)

A different standard-deviation multiplier, baseline window, or primary horizon would each be a new, separately-logged variant — none of that is explored here.
