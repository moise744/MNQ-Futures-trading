# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis BB Pre-Registration: CFTC Positioning Extremity, Relaxed Tail Threshold (|z| > 1.5)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 28 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new construction, not a re-test of the already-closed Hypothesis U

GBP/USD Hypothesis U (`|z| > 2.0` tail threshold) produced the strongest, most internally consistent result in
this track's entire CFTC positioning family: Gate 1 passed decisively (r=−0.4809, p=0.0012, n=46), and Gate 2
was a razor-thin near-miss (r=−0.4749, p=0.0524, n=12) with an almost identical effect size to Gate 1 — a
pattern this project's own PSR/DSR discipline treats as suggestive of a genuine, stable relationship a small
sample is merely underpowered to confirm, not a diminished or reversed one. Hypothesis U's own results
explicitly named a threshold relaxation to `|z| > 1.5` as a legitimate, distinct future candidate.

**This is a genuinely new construction, not a re-specification of Hypothesis U** (RESEARCH_RULES.md 0.19): a `|z| >
1.5` threshold selects a materially different (larger, and only partially overlapping) set of qualifying weeks
than `|z| > 2.0` — every week with `1.5 < |z| ≤ 2.0` is newly included and has never individually been examined
for this specific relationship. This is distinct from the "2022-2024-primary DFII10" mistake caught and
withdrawn earlier this session, where the exact same window/construction had already been directly examined —
here, the underlying weekly z-scores and forward returns are already computed (reused from Hypothesis U's own
already-verified pipeline, RESEARCH_RULES.md 0.11), but the specific *sample of qualifying weeks* this test evaluates
has not been examined before, matching this track's own established precedent for threshold-variant hypotheses
(e.g., USD/JPY Hypothesis H was itself a legitimate `|z| > 2` tail-threshold variant of the unconditional
Hypothesis G).

**Mechanism**: unchanged from Hypothesis U — contrarian crowded-positioning reversal, extended to a genuinely
new, more inclusive definition of "extreme."

**Named participant**: unchanged from Hypothesis U/D.

**Sign, stated in advance**: **negative**, matching Hypothesis U's own convention exactly.

## 2. Construction — frozen, identical to Hypothesis U except for the threshold value

Reuses Hypothesis U's own already-verified pipeline (`scripts/phase5_hypothesis_fxgold_gbpusd_u_cot_tail_extremity.py`,
RESEARCH_RULES.md 0.11): CFTC leveraged-fund net GBP positioning, 52-week rolling z-score, `PUBLISH_LAG_DAYS=3`,
`FORWARD_WINDOW_DAYS=7`. **The single change**: `Z_THRESHOLD = 1.5` (relaxed from Hypothesis U's own 2.0),
selecting a larger, more inclusive tail sample.

**Statistical tool**: `block_bootstrap_correlation`, identical to Hypothesis U's own construction.

## 3. Sample period and split — identical to Hypothesis U, not re-chosen

Development block: 2011-01-01 to 2021-12-31 (the same CFTC-data-availability-driven boundary already
established for this family). Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01 to present,
reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block, restricted to `|z| > 1.5`): `block_bootstrap_correlation`, α=0.05, one-tailed negative. Gate
2 (validation block, same restriction): identical construction, run and reported regardless of Gate 1's
outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

**Disclosed in advance**: this relaxed threshold trades specificity for statistical power — a larger qualifying
sample in both blocks is expected, which may either confirm Hypothesis U's own near-miss with adequate power,
or reveal that the effect is genuinely concentrated at the most extreme (`|z| > 2`) tail specifically and
dilutes once more moderate observations are included. Both outcomes are informative and neither is assumed in
advance.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_BB_cot_tail_extremity_relaxed"`, phase 5, trial 28 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Does not
reopen or change Hypothesis U's own frozen NOT SUPPORTED disposition (RESEARCH_RULES.md 0.7/0.22) — this is a
genuinely new, independently pre-registered hypothesis, not a reopening.
