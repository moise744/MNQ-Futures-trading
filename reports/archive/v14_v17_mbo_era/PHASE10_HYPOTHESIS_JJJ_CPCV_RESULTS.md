# MNQ Phase 10 — Hypothesis JJJ CPCV Results: 28/28 (100%) Paths Correctly Signed and Significant — the Strongest Stability Result of the Entire Session

**Result: every single one of the 28 combinatorial sub-period paths in the dev block is correctly signed
(negative) AND independently statistically significant.** Diagnostic, not logged against the variant budget.
Script: `scripts/phase10_hypothesis_jjj_cpcv.py`.

## 1. Result

Reference (pooled dev block): n=995, r=−0.2991, p=0.0000.

| Metric | Value |
|---|---|
| Mean r across 28 paths | −0.2892 |
| Median r | −0.2868 |
| Std dev | 0.0631 |
| Min / Max | −0.4045 / −0.1680 |
| **Paths correctly signed (negative)** | **28/28 (100.0%)** |
| **Paths p<0.05 AND correctly signed** | **28/28 (100.0%)** |
| Paths wrong-signed | 0/28 |

## 2. Context — how this compares to every other CPCV check this session

| Candidate | Paths correctly signed | Paths independently significant |
|---|---|---|
| XAU/USD H43 (breakeven, entry threshold) | 25/28 (89.3%) | 16/28 (57.1%) |
| MNQ FFF (breakeven, rates channel) | 25/28 (89.3%) | 12/28 (42.9%) |
| **MNQ JJJ (dollar index)** | **28/28 (100%)** | **28/28 (100%)** |

**This is the most stable result produced by this project on either track, in either session.** The
dollar-index/MNQ relationship does not merely hold on average — it held in every single one of 28
overlapping-but-distinct combinatorial sub-samples of the 2020-2023 dev block, with no reversed or
insignificant path anywhere. The standard deviation across paths (0.063) is also notably tight relative to
the pooled estimate's own magnitude (0.299), further reinforcing the stability picture.

## 3. What this does and does not resolve

**Does not resolve the DSR tension** (see `PHASE5_HYPOTHESIS_JJJ_RESULTS.md` §6 and
`MNQ_VARIANT_BUDGET_DSR_BENCHMARK_SECOND_CORRECTION.md`) — CPCV addresses estimate stability across
sub-periods, a different question from DSR's own Sharpe-magnitude-vs-trial-count correction. Both checks
exist and should be read together, exactly as this project's own standard requires (0.5).

**Does substantially strengthen the overall picture**: a correctly-signed, cost-clearing, independently
validation-block-significant result (Phase 5), now shown to be essentially perfectly stable across every
combinatorial decomposition of its own dev-block data (Phase 10). PBO was not run — JJJ was a single, frozen,
non-adaptive construction with no competing variant set to compare (unlike the rates-channel family's own
threshold escalation), so a PBO overfitting-artifact check is not applicable in the same sense here.

## 4. Variant budget

Not logged against the variant budget — Phase 10 diagnostic on an already-tested candidate.
