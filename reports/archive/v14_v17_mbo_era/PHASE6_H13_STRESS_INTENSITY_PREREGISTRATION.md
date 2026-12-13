# Phase 6 — Idea #13 Reframed: Is Kyle's λ Magnitude a Stress-Intensity Proxy? — Pre-Registration

**Written and committed before any number below is computed.**

## 1. Why this test, and what it is not

`reports/PHASE6_H13_KYLE_LAMBDA_CONDITIONING_RESULTS.md` (trial 6) tested whether |λ| magnitude predicts
which of idea #18 (continuation) or idea #14/H22 (reversion) dominates a given day. That test came back
NULL/INCONCLUSIVE because the four mechanically-selected out-of-sample days (third Wednesday of
Feb/May/Aug/Nov 2020) all happened to show small, tightly-clustered |λ| (0.039–0.067) — nothing like the
original exploratory set's two largest values (2020-03-13: 0.203; 2020-03-20: 0.285, both inside the
COVID-crash window). That report explicitly proposed a **sharper, reframed candidate**: *"|λ| magnitude may
simply be tracking crash/stress-regime intensity... rather than a genuine day-to-day continuation-vs-
reversion switch"* — offered as "a new, more specific candidate hypothesis worth its own future test," not
run at the time.

**This is that test.** It is deliberately narrower than the original H13: it does not touch idea #18 or
idea #14/H22 at all, and it does not ask whether λ predicts which mechanism wins. It asks only: **does |λ|
reliably separate historically-documented, exogenously-dated market-stress days from ordinary days?**

## 2. Day selection — exogenous, not drawn from our own measurements

**Stress-candidate days: March 9, 12, 16, and 18, 2020** — the four days the S&P 500 triggered market-wide
circuit-breaker trading halts during the COVID crash, a matter of public market-structure record, not a
selection derived from anything measured in this project's own data. All four exist in the corpus as
full-sized files (116–223MB, confirmed before this pre-registration was finalized). **2020-03-13 and
2020-03-20** (already in the original exploratory set, λ = 0.203 and 0.285 respectively) sit inside the same
crash window and are reused as already-computed reference points, not recomputed.

**Calm-comparison days: the four days already computed in trial 6's own replication** (2020-02-19, 05-20,
08-19, 11-18 — third Wednesday of Feb/May/Aug/Nov, |λ| = 0.042, 0.067, 0.039, 0.067) — reused directly, not
recomputed, since they were fixed and published before this pre-registration existed and were selected for
an unrelated purpose (out-of-sample replication of the original H13 claim), making them a clean,
non-cherry-picked calm-day reference.

**2020-01-02** (original exploratory calm reference, λ = −0.040) is also reused as a second calm anchor.

## 3. What is tested

**Zero new code.** Reuses `scripts/test_h13_regime_conditioning.py::compute_lambda` exactly as built
(`engine.features.regime.KyleLambdaEstimator`, `window_trades=500`, `max_events=500,000`) on the four new
March dates only — every other number in this test is already-published, reused verbatim.

## 4. Falsifiable prediction

**If |λ| is a stress-intensity proxy:** all four new circuit-breaker days should show |λ| clearly larger
than the calm-day cluster (max 0.067) and in the same order of magnitude as the two already-known crash-
window days (0.203, 0.285) — i.e., a visible two-cluster separation between {calm days} and {crash-window
days} that lines up with the exogenously-known stress dates, not a continuum with no relationship to the
known dates.

**Falsification:** if the four new circuit-breaker days show |λ| indistinguishable from (or smaller than)
the calm-day cluster, |λ| does not track stress intensity either, and the honest conclusion becomes "|λ|,
as computed here, does not reliably track any regime concept this cycle has tested it against" — a stronger,
more complete negative than trial 6's own inconclusive result.

## 5. What would count as informative, stated before looking

- **Clean separation** (all four new days ≥ ~0.1, well above the calm cluster): supports the stress-
  intensity reading — still not sufficient on its own to make λ a tradable regime input (no live-
  observability, latency, or realizability testing done here), but a genuine, useful structural finding.
- **Partial separation** (some but not all four elevated): reported honestly as partial/mixed, not rounded
  up.
- **No separation**: falsifies the reframed hypothesis outright, and combined with trial 6's own null result,
  would mean two independent tests have now failed to find *any* regime concept that |λ| magnitude reliably
  tracks on this corpus — a stronger basis for deprioritizing this estimator in future regime work than
  either result alone.

## 6. What would NOT count as a fair test

- Adjusting `window_trades` or `max_events` after seeing a result.
- Cherry-picking which of the four new days to report if results are mixed — all four reported.
- Treating a positive result as validating |λ| as a live, tradable regime switch — this is a structural,
  discovery-only finding (RESEARCH_RULES.md 0.20); any 2026 threshold would need separate calibration on the
  development months.
- Using 2026 data — forbidden regardless of outcome.

## 7. Variant-budget bookkeeping

**This is a refinement of the existing idea #13 line of inquiry (trial 6), testing a sharper version of the
same underlying question (does λ track a real regime concept), not a new mechanism from the hypothesis
register** — treated the same way idea #3's refinement of idea #14/H22 and every Step 8 realizability test
this cycle have been treated: no new slot. **Cumulative trial count remains 12 of 18.**
