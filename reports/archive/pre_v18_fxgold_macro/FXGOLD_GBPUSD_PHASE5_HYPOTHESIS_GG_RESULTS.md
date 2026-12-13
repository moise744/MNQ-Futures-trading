# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis GG Results: Advanced-Foreign-Economies Dollar Index Momentum

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — two genuine near-misses in OPPOSITE directions, at a materially larger sample size than this track's own monthly-cadence predictors

## Gate 1 — Development block (2008-2021)

n=3,465 (daily observations). Pearson correlation: `dtwexafegs_mom` vs. forward 1-day GBP/USD return.

r=−0.0298, p=0.0790 — correctly signed (predicted negative), a genuine near-miss.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=742 (daily observations).

r=+0.0674, p=0.0667 — **wrong-signed** (predicted negative), also a genuine near-miss, but reversed direction.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A within-hypothesis sign flip, but a genuinely more finely-balanced one than most of this track's own
calendar-family sign flips (Hypotheses M, Q, HH, KK)** — those were typically weak-in-one-direction and
weak-or-near-miss in the other; here BOTH gates are individually near-misses (p=0.0790 and p=0.0667), just
pointing opposite ways, at a materially larger sample size (n=3,465 and n=742, daily rather than monthly
cadence) than the discount-rate-channel survey/hard-data family this session has otherwise focused on. This is
a genuinely ambiguous result — not a decisive rejection, but also not the kind of consistent, strengthening
lean that would justify treating it as an encouraging near-miss the way RSAFS's own validation-block result
was.

**Given the genuine ambiguity (unlike HOUST's clean double-wrong-signed null), a cross-pair replication on
EUR/USD is judged worth pursuing** — EUR/USD retains comfortable budget (8 remaining), and testing whether
this specific sign-flip pattern is GBP/USD-idiosyncratic or shared across pairs is itself informative, distinct
from merely replicating an encouraging result. USD/JPY's own replication is deferred given its critical budget
scarcity (4 remaining) — will only be pursued if EUR/USD's own result meaningfully clarifies the picture.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=33`. **GBP/USD variant budget: 33 of 40 used,
7 remaining.**
