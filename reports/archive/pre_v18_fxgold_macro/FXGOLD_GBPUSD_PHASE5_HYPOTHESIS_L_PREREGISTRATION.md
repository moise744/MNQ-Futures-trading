# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis L Pre-Registration: Monday-to-Tuesday Reversal ("Turnaround Tuesday")

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 12 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the decisive third leg of the Turnaround Tuesday replication

USD/JPY Hypothesis R (this track's own strongest calendar-family lead) showed a correctly-signed, strengthening
Monday-to-Tuesday reversal correlation in both blocks (dev r=−0.0865, p=0.0840; validation r=−0.1166,
p=0.2050) — NOT SUPPORTED under the frozen rule, but a genuinely consistent near-miss. EUR/USD Hypothesis L did
**not** replicate this: both blocks wrong-signed and weak (dev r=+0.0231, p=0.6660; validation r=+0.0322,
p=0.7410) — a clean non-replication. **This hypothesis is the decisive third leg**: if GBP/USD also fails to
replicate (wrong-signed or clean null), the balance of evidence would favor USD/JPY-R's own result being either
a pair-specific (yen funding-currency-related) phenomenon or a chance pattern in a single pair's data — not a
generalizable FX-market reversal effect. If GBP/USD *does* replicate with the same correctly-signed pattern
USD/JPY-R showed, that would meaningfully change the interpretive picture (though still not itself flip
USD/JPY-R's own frozen NOT SUPPORTED disposition, per RESEARCH_RULES.md 0.7 — no result reopens an already-closed
hypothesis; it would instead motivate a distinct, freshly-pre-registered pooled or extended-power test as a
future candidate).

**Mechanism**: identical to USD/JPY-R and EUR/USD-L — a Monday selloff (or rally) followed by partial
profit-taking or short-covering into Tuesday, producing mean reversion. Disclosed honestly, matching both
prior legs' own §1: an equity-context source observation (Kathy Lien seed #85), tested fresh on GBP/USD.

**Sign, stated in advance**: **negative correlation** — Monday's own daily return and the immediately following
Tuesday's own daily return are negatively correlated.

## 2. Construction — frozen, identical to USD/JPY-R and EUR/USD-L except the FX pair

For each week, pair Monday's own daily return with the immediately following (positionally adjacent) Tuesday's
own daily return, excluding weeks where a holiday breaks the adjacency (identical method to the prior two
legs' own §2). **Statistical tool**: `block_bootstrap_correlation`, `block_size=5`.

## 3. Sample period and split

Identical to the prior two legs: dev 2008-2021, validation 2022-2024, holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed negative (r < 0). Gate 2 (validation block): same construction, run and
reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_L_turnaround_tuesday_reversal"`, phase 5, trial 12 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), not a directional trading strategy. No claim that GBP/USD's own result will match either
prior pair's own — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. This hypothesis's own
result, whichever way it lands, does not itself reopen USD/JPY-R's own frozen disposition (0.7) — it only
informs the interpretive question of whether that result generalizes, a separate question from whether it is
correct on its own already-closed terms.
