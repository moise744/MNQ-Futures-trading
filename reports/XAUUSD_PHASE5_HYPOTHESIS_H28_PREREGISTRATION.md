# XAU/USD Phase 5 — Hypothesis H28 Pre-Registration: LBMA AM Gold Fix Pre-Fix Drift

**Track:** XAU/USD. **Phase:** 5 — a deliberate, disclosed variant of H27 (RESEARCH_RULES.md 0.19), not a new mechanism
family. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). Uses only already-owned XAU/USD
Dukascopy minute data — no new acquisition, and reuses H27's exact construction with one input changed.

## 1. Why this is a legitimate variant, not manufactured trial-padding

H27's own pre-registration (§6) explicitly named "testing the AM fix instead of or alongside the PM fix" as a
candidate future variant requiring its own fresh justification before being pursued. That justification now
exists: the literature H27 was sourced from explicitly describes the historical fixing anomaly as **"more
prevalent in the afternoon fixing"** than the morning fixing, offering a specific, stated structural reason
(the PM fix uniquely overlaps both London and New York trading hours, giving it materially higher liquidity and
participation than the AM fix). This makes the AM fix a genuinely informative complementary test, with a
real, literature-grounded, ex-ante-uncertain prediction — **not** a search for a second window that might
happen to backtest better. If the AM fix shows the same strong effect as H27's PM result, that weakens the
"PM-specific, liquidity/overlap-driven" causal story; if it shows a materially weaker or absent effect (the
literature's own expectation), that corroborates H27's finding as genuinely fix-specific rather than an
artifact of the 30-minute-window construction itself, which is exactly the kind of robustness check RESEARCH_RULES.md
0.7 calls for on a surprising result.

## 2. Mechanism and named loser

Identical to H27 §1, applied to the **AM fix** (nominally 10:30 London) instead of the PM fix (15:00 London).
Same named loser (AM-fix benchmark-referencing participants).

## 3. Construction — frozen, no parameter search, identical to H27 except the clock time

1. Convert corpus timestamps to `Europe/London` local time (`engine.xauusd_corpus.to_session_time`).
2. `pre_fix_return[day] = close(10:30 London) - close(10:00 London)` (fixed 30-minute pre-fix window,
   consistent with H27's own window length — not re-optimized).
3. `signed_edge_return[day] = -pre_fix_return[day]`.
4. Descriptive-only, non-gating: post-fix window `close(11:00 London) - close(10:30 London)`.

## 4. Sample period

**2004-01-01 → 2015-03-19** — identical to H27, same pre-reform structural restriction (the AM fix's own
market structure changed at the same March 2015 reform date as the PM fix).

## 5. Statistical test and decision rule — sign-gated per the H4 lesson, identical machinery to H27

**Gate 1**: `block_bootstrap_mean(signed_edge_return, block_size=3, n_bootstrap=2000, seed=0)` vs. null=0.
Requires both p<0.05 **and** a positive mean.

**Gate 2** (only if Gate 1 passes): mean `signed_edge_return` vs. mean worst-case round-trip spread cost
(`round_trip_spread_cost_points`, `WORST_CASE_INFLATION=1.0`, identical convention to H27).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory**, against the full cumulative trial population (28 trials once logged).

## 6. Variant-budget logging

`hypothesis_id="XAU_H28_am_fix_predrift"`, phase 5, trial 28 of the declared 50. Logged explicitly as a
declared variant of H27 (0.19), not a new mechanism family.

## 7. What this result would and would not mean

A null AM-fix result does not falsify H27 — it corroborates the literature's own asymmetry claim and sharpens
the mechanistic story. A strong, PM-comparable AM-fix result would not itself validate either as tradeable
(both would still need to clear Gate 2/DSR independently, and H27 already did not), but would suggest the
effect is a more general fixed-clock-time liquidity/impact phenomenon rather than something specific to the PM
fix's unique session overlap — a genuinely different, more general claim worth noting if it occurs, not
something to chase further parameter variations to confirm.
