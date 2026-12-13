# XAU/USD Phase 5 — Hypothesis H27 Pre-Registration: LBMA PM Gold Fix Pre-Fix Drift

**Track:** XAU/USD. **Phase:** 5 — a genuinely new mechanism family (benchmark/fixing price-impact, distinct
from H12's options-gamma event-volatility angle and H26's positioning angle), sourced from a fresh WebSearch
discovery pass following the 2026-08-10 dealer-inventory pass (§6a of the consolidated synthesis) that hit
real data blockers on three candidates without producing a testable hypothesis. **Status:** FROZEN before any
result is seen (RESEARCH_RULES.md 0.20). Uses only already-owned XAU/USD Dukascopy minute data — no new acquisition.

## 1. Source, mechanism, and named loser

A fresh discovery search surfaced a specifically-cited, regulator-scrutinized academic and journalistic
literature on the historical LBMA Gold Fix (the twice-daily phone-based benchmark-setting process, replaced in
March 2015 by the electronic LBMA Gold Price auction): documented, statistically unusual price patterns
concentrated around the fixing windows beginning roughly in 2004, described in the literature as more
prevalent in the **afternoon (PM) fixing** specifically and tending toward **downward price moves** into the
fix. This pattern was influential enough to contribute to the 2014–2015 LBMA Gold Price reform.

**Mechanism**: the old Gold Fix concentrated a large share of the day's physical and benchmark-referenced order
flow into one announced, predictable clock time (nominally 15:00 London for the PM fix). A participant able to
anticipate this concentration (or place opportunistic orders into it) has a structural timing/informational
edge over benchmark-taking participants who must transact at or near the fix price regardless of a run-up or
run-down immediately beforehand.

**Named loser**: participants who reference the PM fix as their execution benchmark (miners/producers hedging
forward sales, some ETF creation/redemption flow, other physical dealers using the fix specifically for its
transparency) and therefore cannot avoid trading through whatever price level exists at 15:00 London, regardless
of a systematic pre-fix drift — the counterparty side of any pre-fix directional order flow.

**Why the sample period is restricted, not defaulted (RESEARCH_RULES.md 0.3, 0.16)**: the literature's own documented
anomaly is specific to the *old*, phone-based fixing mechanism. The March 2015 reform replaced it with a
different market structure (an electronic, multi-participant auction explicitly designed to remove this kind
of concentration/predictability). Testing this mechanism past the reform date would test a structurally
different process under the same hypothesis — **the sample is restricted to 2004-01-01 → 2015-03-19** (the day
before the reform took effect), not this track's usual full-corpus or 2003–2018 development-block default.

## 2. Construction — frozen, no parameter search

1. Convert all corpus timestamps to `Europe/London` local time via `engine.xauusd_corpus.to_session_time`
   (DST-aware, already-built infrastructure — no new engine module needed).
2. For each London calendar day in the sample with valid data at both clock times: `pre_fix_return[day] =
   close(15:00 London) - close(14:30 London)` — a fixed, 30-minute, clock-time-anchored window immediately
   preceding the nominal PM fix time. Both endpoints are determined purely by clock time, known in advance —
   this is a directly implementable rule (short at 14:30, cover at 15:00 every London trading day), not a
   lookahead-dependent construction.
3. `signed_edge_return[day] = -pre_fix_return[day]` (the return of being short over this window) — positive
   values confirm the literature's predicted downward-drift-into-the-fix mechanism.
4. Days with a missing bar at either clock time (holidays, data gaps) are dropped, not imputed.

**Explicitly descriptive, non-gating context (reported but does NOT affect the Gate 1/2 decision, to avoid
multiple comparisons within a single hypothesis)**: the same construction applied to the **post-fix** window,
`close(15:30 London) - close(15:00 London)`, reported alongside the primary result as a check on whether any
pre-fix move shows a same-day reversal — informative, not a second test.

## 3. Sample period

**2004-01-01 → 2015-03-19** (pre-reform only), per Section 1's disclosed, literature-matched restriction.

## 4. Statistical test and decision rule — sign-gated per the H4 lesson

**Gate 1**: `block_bootstrap_mean(signed_edge_return, block_size=3, n_bootstrap=2000, seed=0)` vs. null=0.
Decision requires **both** p<0.05 **and** a positive mean (downward pre-fix drift confirmed, i.e. the short
strategy is profitable on average). A significant negative mean is FALSIFIED — wrong-signed (drift actually
runs upward into the fix).

**Gate 2** (only if Gate 1 passes): mean `signed_edge_return` vs. mean worst-case round-trip spread cost
(gold's own spread at the 14:30 entry bar and 15:00 exit bar, same construction as prior hypotheses,
`round_trip_spread_cost_points`).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory as part of this hypothesis's own results report**, per the standing requirement, against
the full cumulative trial population (27 trials once this one is logged).

## 5. Variant-budget logging

`hypothesis_id="XAU_H27_pm_fix_predrift"`, phase 5, trial 27 of the declared 50.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different pre-fix window length (e.g. 15 or 60 minutes instead of 30), testing the AM fix (10:30 London)
instead of or alongside the PM fix, or extending the sample past the March 2015 reform date would each be a
new, separately-logged variant — not pursued here without a fresh, independent justification. The post-fix
reversal window is reported descriptively in the results but is explicitly not itself a gated test; promoting
it to one would likewise be a new variant.
