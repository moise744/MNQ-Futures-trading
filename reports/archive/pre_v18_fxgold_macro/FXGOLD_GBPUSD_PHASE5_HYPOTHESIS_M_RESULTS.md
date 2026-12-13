# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis M Results: FOMC Decision-vs-Minutes Magnitude Comparison

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_M_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed in BOTH blocks, completing a clean 3-of-3 cross-pair replication, the most consistent family in this track alongside FOMC meeting-tier

## Gate 1 — Development block (2011-2021)

85 FOMC decision days, mean |2-day reaction| = 0.007641; 85 corresponding minutes-release days, mean =
0.006242. Difference (decision − minutes) = **+0.001400, p=0.0668**, CI=[−0.000116, +0.003350] — correctly
signed, the **closest near-miss of the three pairs tested for this family**.

**Gate 1 FAILS**, by a narrow margin.

## Gate 2 — Validation block (2022-2024)

24 FOMC decision days, mean |2-day reaction| = 0.011688; 23 corresponding minutes days, mean = 0.008556.
Difference = **+0.003131, p=0.3076** — correctly signed, and a **larger point estimate than the development
block's own** (+0.001400 → +0.003131), the smaller validation sample keeping the CI too wide for significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing a clean three-pair replication, this track's second most consistent cross-pair family

**A cross-pair comparison, now complete across all three pairs**:

| Pair | Dev diff | Dev p | Validation diff | Validation p |
|---|---|---|---|---|
| USD/JPY (S) | +0.002040 | 0.0916 | +0.003108 | 0.1620 (larger than dev) |
| EUR/USD (M) | +0.001479 | 0.1248 | +0.001596 | 0.3400 (essentially same as dev) |
| GBP/USD (M) | +0.001400 | 0.0668 | +0.003131 | 0.3076 (larger than dev) |

**All three pairs show a correctly-signed development-block near-miss and a validation-block point estimate
that is stable or larger — no pair reverses sign, and no pair collapses toward zero.** This is a genuinely
consistent, well-replicated cross-pair pattern — the second family in this entire track (after the FOMC
meeting-tier family itself) to show this level of cross-pair agreement, and a materially different outcome
from the Turnaround Tuesday family's own decisive non-replication earlier this session.

**Still, honestly, formally NOT SUPPORTED for every individual pair** under this track's own frozen two-gate
rule (RESEARCH_RULES.md 0.20) — no single pair's own dev-block result clears α=0.05, so none of the three individual
hypotheses (USD/JPY-S, EUR/USD-M, GBP/USD-M) changes its own disposition on the basis of this cross-pair
consistency (RESEARCH_RULES.md 0.7 — this is a synthesis, not a reopening). What this consistency *does* legitimately
support, disclosed plainly: **a well-motivated case for a future, freshly-pre-registered pooled test** —
combining all three pairs' own qualifying-event samples into a single, larger, cross-pair statistical test
(a materially different design from three separate per-pair tests, requiring its own explicit pre-registration
under RESEARCH_RULES.md 0.19, not performed this round) — as the natural next step for this specific, now
three-pair-consistent family, alongside individually verifying each computed minutes-release date against the
Fed's own published pages (per USD/JPY-S's own §6 disclosure).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=13`. **GBP/USD variant budget: 13 of 40 used, 27
remaining.**
