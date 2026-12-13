# Phase 6 — Idea #13 Reframed: Is Kyle's λ Magnitude a Stress-Intensity Proxy? — Results

Pre-registration: `reports/PHASE6_H13_STRESS_INTENSITY_PREREGISTRATION.md`, written and committed before
any number below was computed. Tooling: `scripts/test_h13_regime_conditioning.py::compute_lambda`
(`engine.features.regime.KyleLambdaEstimator`, `window_trades=500`, `max_events=500,000`), completely
unchanged. Four new, exogenously-dated 2020 days (the S&P 500's own historical circuit-breaker halt dates:
March 9, 12, 16, 18). Calm-day and original crash-window values reused verbatim from already-published
reports. **2020 data only** (discovery/falsification, RESEARCH_RULES.md 0.20).

## Headline result

**Clean, decisive confirmation. 4 of 4 new circuit-breaker days show |λ| above the entire calm-day
cluster, with no overlap.**

| Group | Day | \|λ\| |
|---|---|---|
| Calm | 2020-01-02 | 0.040 |
| Calm | 2020-02-19 | 0.042 |
| Calm | 2020-08-19 | 0.039 |
| Calm | 2020-05-20 | 0.067 |
| Calm | 2020-11-18 | 0.067 |
| **Calm cluster max** | | **0.067** |
| Circuit-breaker (new) | 2020-03-12 | 0.109 |
| Crash-window (original) | 2020-03-13 | 0.203 |
| Circuit-breaker (new) | 2020-03-16 | 0.246 |
| Circuit-breaker (new) | 2020-03-09 | 0.250 |
| Crash-window (original) | 2020-03-20 | 0.285 |
| Circuit-breaker (new) | 2020-03-18 | 0.281 |

**A clean two-cluster separation emerges across all six now-known stress-window days (the two originals plus
four new) versus all five calm days**: every calm day sits at or below 0.067; every stress-window day sits
at or above 0.109 — a gap of more than 1.6x between the nearest neighbors on either side of the boundary,
and most stress days (5 of 6) cluster tightly in the 0.20–0.29 range, well clear of the calm cluster. The
weakest circuit-breaker day (2020-03-12, 0.109) is still clearly separated from the calm cluster's ceiling.

## Reading against the pre-registered criteria

**Meets the "clean separation" bar stated in advance** (§5: "all four new days ≥ ~0.1, well above the calm
cluster"). All four new days clear 0.1; three of four land squarely in the same range as the two
already-known crash days. This is not a marginal or partial result.

## Interpretation

**The reframed hypothesis from `reports/PHASE6_H13_KYLE_LAMBDA_CONDITIONING_RESULTS.md` is supported: |λ|
magnitude, as computed here, reliably tracks stress-regime intensity, even though trial 6 already
established it does not reliably predict which of idea #18/#14 dominates a given *ordinary* day.** These are
not contradictory findings — they are two different, now both well-tested claims about the same estimator:
λ is a **coarse stress-detector** (this test), not a **fine-grained day-to-day mechanism-dominance switch**
(trial 6). Combined, they sharpen what this estimator is actually good for on this corpus.

**This has a plausible, immediate use distinct from the original H13 framing**: not as a signal that picks
which family (fade vs. follow) to trade, but as a **defensive regime flag** — a real-time |λ| elevation
could plausibly serve as an input to the kind of caution RESEARCH_RULES.md 0.11 already calls for structurally
("right-but-early risk... being right but early is indistinguishable from being wrong" on a $2,000 drawdown
budget) and to sizing/governor decisions (0.2/0.3) during detected stress windows, rather than as a directional
entry trigger. This is a **structural, discovery-only finding** (RESEARCH_RULES.md 0.20) — nothing here calibrates a
2026 threshold, tests live-observability, or measures the latency of computing λ in real time (a
`window_trades=500` rolling estimator has an inherent lag, unmeasured here).

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold or a specific live |λ| cutoff.
- Does not retest or change idea #18's or idea #14/H22's own classifications.
- Does not measure the real-time lag of a `window_trades=500` λ estimator — precisely the kind of
  estimation-lag question this cycle already flagged as foundational (Q23/Q43, session 22) and answered
  unfavorably for a different estimator (a 100-trade window took 15.6–278s depending on the day). A
  500-trade λ window would very plausibly be slower still on quiet days, which would blunt its usefulness
  as a fast, real-time "stress just started" flag even though the retrospective, full-day separation shown
  here is clean.
- Only one stress event (the March 2020 COVID crash) is represented in the corpus — six days *within* one
  historical episode is not the same as evidence the pattern generalizes to a *different* future stress
  event with different characteristics (RESEARCH_RULES.md 0.20's "no data from 2021–2025... cross-regime non-
  stationarity cannot be tested" limitation applies directly here).
- Not live-observable-classified (RESEARCH_RULES.md 0.22) — Kyle's λ from trade-sign and price-impact data should be
  computable from both vendors' feeds in principle, but this has not been checked.

## Classification

**Reframed H13 (λ as stress-intensity proxy): VALIDATED as a retrospective, single-episode, discovery-only
structural finding.** This is the cleanest, most decisive result to come out of the idea #13 line of
inquiry — a sharper and more useful claim than the original hypothesis, found precisely by following
RESEARCH_RULES.md's own falsification-first discipline (the original claim was tested honestly, came back null, and
the null result's own write-up proposed a better-specified alternative rather than abandoning the estimator
outright).

## Multiple-comparisons / variant-budget bookkeeping

Refinement of trial 6 (idea #13), not a new mechanism — same treatment as every other Step 8/replication
test this session. **Cumulative trial count remains 12 of 18.**
