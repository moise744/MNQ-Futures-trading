# Phase 5 — Idea #4 (Iceberg / Refreshing-Wall Absorption) — Results

Pre-registration: `reports/PHASE5_H4_ICEBERG_ABSORPTION_PREREGISTRATION.md`, written and committed before
any number below was computed. Tooling: `engine/features/iceberg_absorption.py::
IcebergAbsorptionDetector` (new, purpose-built — full episode-lifetime tracking, not a fixed post-
promotion window). Run via `scripts/test_h4_iceberg_absorption.py`. Same four 2020 days as every prior
test this cycle, `ratio_threshold=3.0`, `min_cumulative_fill=10`, first 300,000 events each
(discovery/falsification only, RESEARCH_RULES.md 0.20).

## Results — episode counts by classification

| Day | episodes completed | iceberg (ratio≥3.0) | non_iceberg (ratio<3.0) | excluded (fill<10) |
|---|---|---|---|---|
| 2020-01-02 | 25,957 | **2** | 141 | 25,814 (99.4%) |
| 2020-03-13 | 63,050 | **0** | 12 | 63,038 (99.98%) |
| 2020-06-15 | 33,187 | **0** | 7 | 33,180 (99.98%) |
| 2020-03-20 | 58,768 | **0** | 10 | 58,758 (99.98%) |

**This is the headline finding, and it is a base-rate finding, not the hypothesis test itself: at the
pre-registered threshold, "iceberg-like" absorption (a level absorbing ≥3x anything it ever displayed,
having also absorbed ≥10 contracts total) is essentially absent from this corpus at the very best price.**
Across four days and roughly 181,000 total best-price episodes, only **2** ever qualified as iceberg-like,
and both of those occurred on a single day. Three of the four days produced **zero** iceberg episodes. This
alone makes the pre-registered H4 primary comparison impossible to run with any statistical power.

## Why the primary H11-style significance test cannot be trusted here, even where it "ran"

On 2020-01-02, the script did compute a bootstrap comparison against `n_iceberg=2`, and it reported
"SIGNIFICANT" (p=0.000) at two horizons (500ms, 30s). **This is reported for completeness but is not
trustworthy evidence and should not be read as a finding.** `block_bootstrap_difference` resamples blocks
from the observed data; with only 2 raw observations, the effective block size collapses to 2 and the
resampling distribution is drawn from just those two numbers, repeated — the resulting confidence interval
and p-value describe the arithmetic of 2 points, not a meaningfully estimated population difference. A
p-value near zero from n=2 is a methodological artifact of the block bootstrap being run below its
intended regime, not a real, replicable effect. **This is flagged explicitly rather than reported as
"significant" without qualification**, exactly the kind of unreliable-longer-horizon-count problem the
project's `count_by_horizon` discipline exists to catch, extended here to the sample-size floor itself.

## Interpretation

**H4, as pre-registered, is UNTESTABLE at the chosen threshold on this corpus — not confirmed, not
falsified, genuinely underpowered to the point of having essentially no qualifying observations.** This is
a different, more severe category than idea #7's H7c or idea #11's directional-but-non-significant results
— those had hundreds to tens of thousands of observations per group and simply didn't clear a significance
bar; this test has 0-2 observations in the target group on 3 of 4 days.

**The base-rate finding is itself informative, and consistent with the source document's own reasoning.**
Recall the source material's stated expectation: *"large-tick futures have deep top-of-book but still host
icebergs."* The corollary this result surfaces: **precisely because top-of-book is deep on a large-tick
instrument like MNQ, most levels that absorb a meaningful amount of volume (≥10 contracts) do so within a
modest multiple of what was already displayed** (the "non_iceberg" group, 7-141 episodes/day, is far more
populated than the "iceberg" group) **— a genuinely disproportionate, repeatedly-refreshing absorption
event of the kind idea #4 describes is rare enough that a naive top-of-book ratio filter essentially never
fires.** This does not mean hidden liquidity doesn't exist on MNQ (Lehalle's finding that hidden orders are
"large and growing" is about the market generally, not a claim refuted here) — it means **this specific,
crude operationalization (top-of-book-only, a single ratio computed over the level's entire tenure) is not
a workable filter as pre-registered**, distinct from a claim that the underlying phenomenon is absent.

## What would be needed for a properly-powered re-test (not run here)

Per the pre-registration's own §5, the threshold is not re-tuned after seeing this result within this
trial. If idea #4 is pursued further, it would need a **fresh pre-registration as a new trial**, informed
by what this run has now legitimately established about the corpus (not by searching for whatever value
produces a positive result):

- A materially lower `ratio_threshold` (e.g., derived from the empirical ratio distribution's own upper
  decile among already-qualifying high-volume episodes, computed and fixed *before* looking at any
  forward-response numbers) would very likely be needed to get a workable sample size.
- Alternatively, the durability question could be operationalized more directly as originally worded
  ("test durability conditional on the ratio") using the **continuous** ratio as a regressor against
  episode duration or cumulative fill itself, rather than a binary iceberg/non-iceberg split — avoiding
  the population-collapse a hard threshold produces on a rare phenomenon.
- Either path is a new, separately justified and pre-registered trial, not a continuation of this one.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Does not establish that hidden/iceberg liquidity is absent from MNQ — only that this specific top-of-book,
  whole-episode ratio filter at this threshold essentially never fires on this corpus.
- The non-iceberg group's own forward-response numbers (reported in the script output) are not themselves
  a finding about anything — they were only ever meant as the comparison baseline for the (empty) iceberg
  group.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied, and this question is moot here given the sample-size result.

## Classification

**H4 (as pre-registered): UNTESTABLE / SEVERELY UNDERPOWERED.** Neither confirmed nor falsified — the
qualifying sample (0-2 observations per day in the target group) is too small for the pre-registered
comparison to be run at all, let alone meaningfully. This is reported as an infrastructure/base-rate
finding advancing the research (the threshold itself is now a measured, evidenced quantity for this
corpus, not a guess), rather than forced into either a confirmed or rejected bucket it cannot honestly
occupy.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 5 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] =
trial 3, idea #11 = trial 4, idea #4 = trial 5). Trial 5 is spent — a re-test with a re-justified threshold
would be a new trial, not a re-run of this one, per the pre-registration's own bookkeeping rule (matching
how idea #11's flagged follow-up was treated).
