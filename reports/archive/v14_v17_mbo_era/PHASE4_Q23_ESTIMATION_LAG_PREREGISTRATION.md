# Phase 4 — Q23/Q43 (Estimation Lag / Signature-Plot Floor): Can a Regime Estimator Be Measured Fast Enough to Act On? — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.**
`reports/PHASE4_MIDCYCLE_STOCKTAKE_2.md` found that the hypothesis register's own source document states
*"the two largest question marks are whether the edge clears costs and whether the regime can be measured
fast enough to act on. Test those two first; everything else is downstream"* — and that neither has been
directly tested in 11 trials. This addresses the second (estimation lag), chosen for this session because
it is self-contained and directly explains why idea #12 has sat blocked all cycle. **This is foundational
methodology work, not a fresh mechanism trial — no variant-budget slot consumed. Cumulative trial count
remains 11 of 18.**

## 1. The question, precisely

Every regime-conditioned idea this cycle (#12, #13, and implicitly any future use of #14/H22's reversion
signal gated by regime) implicitly assumes a regime estimator's reading can be trusted **in real time**,
with enough lead time to act before the regime itself has already changed. The source document names this
*"possibly decisive"* (§7): *"Estimation lag may be fatal... every regime estimator is backward-looking and
floored by the signature-plot noise level. If the regime flips faster than we can measure it, the entire
conditional structure... is untradeable."* **This has never been measured directly** — session 15 tested
whether estimators *agree* with each other and whether one (Kyle's λ) predicts a day-level outcome
out-of-sample; neither is the same as asking how much data a fast reading needs before it can be trusted.

## 2. Hypothesis (Q23-lag)

**Definition, reusing existing, already-tested estimators unchanged** (`engine.features.regime.
ContinuationRatioEstimator`, `KyleLambdaEstimator`): for each estimator, run two instances side by side on
the identical trade stream — a **fast** window (`window_trades=100`) and a **slow** window
(`window_trades=1000`, the more reliable, but laggier, reference). At a fixed checkpoint cadence (every 50
trades once both are warm), record the paired reading `(fast(t), slow(t))`.

**Q23-lag (primary):** does the fast reading at time `t` correlate with the slow reading at a **future**
time `t + horizon` (horizons tested: 2s, 10s, 30s), and how does that correlation compare to the
**contemporaneous** correlation (`horizon = 0`)? This directly operationalizes "does the fast estimator have
genuine lead-time value" — if fast(t) correlates with slow(t) (contemporaneous) but that correlation decays
quickly as horizon grows, the fast reading is not usefully *anticipating* anything; it is just a noisier
version of the same-moment truth, with no lead time to offer. If the correlation holds up at meaningful
horizons, the fast estimator has real predictive lead time.

## 3. Falsification criteria — stated before looking

- **Confirms usable lead time:** correlation at a 2s+ horizon remains significant (block bootstrap, p<0.05)
  and is not materially smaller than the contemporaneous (horizon=0) correlation, on at least 2 of 4 days,
  for at least one estimator.
- **Falsifies (confirms the source document's fear):** correlation decays sharply and/or loses significance
  by the shortest tested horizon (2s) on a majority of days, for both estimators — meaning even a 100-trade
  fast window cannot anticipate where a 1000-trade slow window will eventually settle, and idea #12's
  blocking condition is confirmed as a genuine, not merely provisional, obstacle.
- **Null/mixed:** inconsistent across days or estimators, no clean pattern.

**A necessary honesty note, stated before looking:** this test measures *statistical* lead time (does the
fast reading's information content anticipate the slow reading's), not *wall-clock* lead time in an
absolute sense — 100 trades might take anywhere from milliseconds to many seconds depending on activity,
which is itself part of what makes an estimator practically usable or not. The median wall-clock duration
of the fast window (time for 100 trades to accumulate) is reported alongside the correlation results for
exactly this reason — a fast estimator that needs 100 trades and 100 trades take 30 seconds to arrive is
not "fast" in the sense idea #12 needs, regardless of what the correlation analysis shows.

## 4. What would NOT count as a fair test

- Tuning the fast/slow window sizes or the tested horizons after seeing a null result — fixed now.
- Treating a confirmed result as validating idea #13 or unblocking idea #12 outright — this establishes
  only whether *a* fast/slow pair shows lead-time correlation, not that either estimator's absolute
  threshold-based fade/follow classification (already tested, mixed results — session 15) is itself
  reliable.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.

## 5. Method

- **Data:** same four 2020 days used throughout this cycle, first 300,000 events each — discovery/
  falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** one new, general-purpose helper, `engine.features.significance.block_bootstrap_correlation`
  — block-bootstraps **paired** (x, y) observations together (same resampled start indices for both series,
  preserving whatever lead-lag relationship exists), unlike `block_bootstrap_difference`'s independent
  resampling of two unrelated samples. Consistent with the module's existing stated design ("general-purpose
  over any time-ordered sequence of floats"). The lead-lag pairing itself (matching `fast(t)` to the nearest
  `slow` checkpoint at or after `t + horizon`) is done in the analysis script, in-memory, over the already-
  collected checkpoint list — a legitimate research-only post-processing step (RESEARCH_RULES.md Phase 3), not a
  live/causal feature.
- **Significance:** `block_bootstrap_correlation`, `block_size=15` (unchanged convention), `n_bootstrap=2000`.

## 6. Variant-budget bookkeeping

Foundational methodology work per the source document's own stated priority order — **no slot consumed.
Cumulative trial count remains 11 of 18.**
