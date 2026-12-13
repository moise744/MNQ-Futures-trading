# Phase 5 — Idea #18 (Signed-Flow Persistence) Test Results

**Superseded classification, read this first:** the "VALIDATED (calm) / INCONCLUSIVE (stress)" verdict
below was tested on two more days in `reports/PHASE5_REPLICATION_RESULTS.md` and **did not replicate** --
two additional days showed *significant* results in the opposite (reversion) direction at the 5s
horizon. The per-day numbers below remain accurate records of what those two specific days showed; the
regime-conditional interpretation does not survive replication and is superseded by that document's
"WEAK / MOSTLY REJECTED at 5s" reclassification. Read both together.

Pre-registration: `reports/PHASE5_H18_FLOW_PERSISTENCE_PREREGISTRATION.md` (written and committed before
any of the numbers below were seen). Tooling: `engine/features/flow_persistence.py::
BurstConditionedResponse`, run via `scripts/test_h18_flow_persistence.py`. **2020 data only**
(discovery/falsification, RESEARCH_RULES.md 0.20) -- first 300,000 events of each day.

Burst definition (pre-registered): trailing 10s window, |participation_rate| >= 0.5, >= 20 contracts of
trailing volume, window must be time-warm (elapsed >= 10s since first trade in window).

## Results

### 2020-01-02 (calm day)

| Horizon | Unconditional R(h) | Burst-conditioned R(h) | Diff (95% CI) | p-value |
|---|---|---|---|---|
| 100ms | +0.0338 | +0.0789 | +0.0452 [+0.0163, +0.0807] | 0.0000 **SIGNIFICANT** |
| 500ms | +0.0294 | +0.0615 | +0.0321 [-0.0081, +0.0720] | 0.1210 not significant |
| 1s | +0.0287 | +0.0838 | +0.0551 [+0.0212, +0.0918] | 0.0000 **SIGNIFICANT** |
| 5s | +0.0334 | +0.1681 | +0.1346 [+0.0394, +0.2341] | 0.0030 **SIGNIFICANT** |
| 30s | +0.0538 | +0.2497 | +0.1959 [+0.0316, +0.3582] | 0.0150 **SIGNIFICANT** |

1,254 burst-qualifying trades out of 8,370 total tracked fills. **4 of 5 horizons are statistically
significant** (block bootstrap, block size 15, 2000 resamples -- `engine/features/significance.py`;
only 500ms misses significance, and its point estimate and CI still point the same direction). The
burst-conditioned response is larger at every horizon and *grows* with horizon while the unconditional
baseline stays roughly flat -- a real, statistically supported confirmation of idea #18 on this day.

### 2020-03-13 (stress day)

| Horizon | Unconditional R(h) (N) | Burst-conditioned R(h) (N) | Diff (95% CI) | p-value |
|---|---|---|---|---|
| 100ms | +0.1183 (18,509) | +0.1974 (841) | +0.0791 [-0.2815, +0.4554] | 0.6370 not significant |
| 500ms | +0.1126 (18,509) | +0.1168 (841) | +0.0043 [-0.4409, +0.4658] | 0.9450 not significant |
| 1s | +0.0959 (18,508) | +0.0250 (841) | -0.0709 [-0.5129, +0.3741] | 0.7580 not significant |
| 5s | -0.0165 (18,491) | -0.2151 (835) | -0.1986 [-0.8096, +0.3943] | 0.5270 not significant |
| 30s | -0.0543 (18,331) | +0.2535 (831) | +0.3077 [-1.4706, +2.0621] | 0.7260 not significant |

841 burst-qualifying trades out of 18,509 total tracked fills. **None of the five horizons are
statistically significant** -- every confidence interval comfortably contains zero, and several are very
wide (e.g. 30s: [-1.47, +2.06]). Right-censoring was checked and ruled out (835/841 and 831/841 resolved
at 5s/30s) -- the wide intervals reflect genuine sampling uncertainty and within-day autocorrelation
(block bootstrap, block size 15), not a censoring artifact.

## Interpretation

**This is a materially different, and more honest, picture than the point estimates alone suggested,
and the correction is reported here explicitly rather than smoothed over.** The original version of
this report (before significance testing was added -- see `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`
and project memory for the sequence of events) described the stress day as showing a "specific, falsifying
data point" where bursts showed *stronger* reversion than baseline. **That characterization is not
supported once sampling uncertainty is accounted for.** The stress-day point estimates still show the
same pattern (short-horizon continuation-like, mid-horizon reversal, 30s flip), but **none of it is
statistically distinguishable from noise** at this sample size (841 conditional observations, block
bootstrap). The correct, honest statement is: **on the stress day, this test is inconclusive, not
falsifying.**

- **Calm day: real, statistically supported confirmation** (4/5 horizons significant).
- **Stress day: no significant finding either way** -- the data neither confirms nor cleanly falsifies
  idea #18 here; the achieved power (N=841 conditional, block-correlated) is simply too low to
  distinguish the observed pattern from chance.

This changes how `reports/PHASE3_REGIME_AGREEMENT.md`'s η-vs-R(h) disagreement on 2020-03-13 should be
read too: it remains a real, direct measurement (that finding did not depend on this test), but this
test's own contribution to explaining *why* is now inconclusive rather than a confirmed second
data point. See `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md` for whether the queue-promotion
mechanism's stress-day result survives the same significance check better.

## Classification

**Idea #18: VALIDATED on the calm/low-volatility regime (statistically significant at 4 of 5 horizons);
INCONCLUSIVE on the stress/high-volatility regime (point estimates suggest a different pattern, but none
reach significance at this sample size).** This is a downgrade from this report's original
"CONDITIONALLY VALIDATED... contradicted in a stress regime" language, made after adding proper
significance testing -- recorded here as a correction, not quietly overwritten, because being willing to
walk back an overstated finding is exactly what RESEARCH_RULES.md's falsification-first discipline requires.

## What this does NOT establish

- **2020-only.** Per RESEARCH_RULES.md 0.20, nothing here may be used to calibrate a 2026 threshold or estimate
  expectancy. It is existence/falsification evidence for the mechanism, on two days.
- **Not a strategy result.** This is a signal-level, diagnostic comparison (unconditional vs.
  burst-conditioned aggregate response), not a single-slot sequential simulation (RESEARCH_RULES.md 0.16) --
  no fill probability, queue position, cost, or window/single-slot constraint has been applied. The
  diagnostic-vs-realizable gap is the entire remaining distance to a tradable rule.
- **Two days is two days.** A regime split this clean on the first two days tested is encouraging but
  not a validated regime-conditioning rule -- it needs replication across more days (still within 2020,
  per corpus discipline) before being treated as reliable, and a principled definition of "which regime
  am I in right now" (tying back to the still-unresolved question of how to combine the four disagreeing
  Section 2 estimators) before it could ever gate a real decision.
- **Burst definition is a first reasonable choice, not tuned or validated on its own** (10s window, 0.5
  threshold, 20-contract floor) -- sensitivity to these parameters has not been checked.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 1 of 18** (`reports/PHASE2_SPLIT_AND_BUDGET.md`) -- this is the first hypothesis
test run this cycle. Idea #18 occupies its one slot; further parameter variants of this same test
(different burst thresholds/windows) would count against this slot's own internal trial budget for
reporting purposes, not open new slots, per the split/budget report's own rule.
