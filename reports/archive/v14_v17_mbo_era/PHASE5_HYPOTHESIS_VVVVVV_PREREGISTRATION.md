# MNQ Phase 5 — Hypothesis VVVVVV Pre-Registration: US Economic Policy Uncertainty (EPU) as a Growth/Discount-Rate-Channel Predictor for MNQ

**Pre-registered BEFORE any result is seen (RESEARCH_RULES.md 0.7/0.20).** This document freezes the mechanism,
predictor, target, statistical test, and decision rule. Nothing below may be adjusted after the result is
computed.

## 0. Novelty check (confirmed genuinely fresh for MNQ)

The US Economic Policy Uncertainty (EPU) Index (Baker, Bloom & Davis) has already been tested once in this
project — Hypothesis H59 on the XAU/USD track, predicting gold's own forward return via a safe-haven-inflow
channel (POSITIVE sign), NOT SUPPORTED (wrong-signed). A full-text search of every MNQ `PHASE5_HYPOTHESIS_*`
report and `config/project_config.yaml`'s `mnq_track` section confirms EPU has **never** been used as a
predictor for MNQ — this is a genuinely fresh test on a different instrument, via a different mechanism and a
different predicted sign, per RESEARCH_RULES.md 0.12's non-transfer principle (H59's own wrong-signed disposition for
gold carries no evidentiary weight for this MNQ-specific test, and vice versa).

## 1. Mechanism (RESEARCH_RULES.md 0.6 — named loser)

Baker, Bloom & Davis's own original research (2016, *Quarterly Journal of Economics*) documents that elevated
economic policy uncertainty precedes reduced corporate investment, hiring, and output growth — firms
rationally delay capital-allocation decisions when the policy environment (tax, trade, regulatory) is
unclear. This is a distinct causal channel from H59's own safe-haven-inflow story: it is an **economic-damage/
discount-rate channel**, not a flight-to-safety channel. Nasdaq-100 constituents are disproportionately
long-duration growth companies whose valuations depend heavily on expected future earnings — both the direct
economic-damage channel (weaker realized growth) and an indirect discount-rate channel (uncertainty raising
the required risk premium on long-duration cash flows) predict elevated EPU should be a headwind for forward
MNQ returns.

**Predicted sign: NEGATIVE.** EPU's own level in month m is predicted to negatively predict MNQ's own return
in month m+1.

**Named loser**: an MNQ participant holding long-duration growth exposure through a period of elevated policy
uncertainty without adjusting for the risk that realized growth or the applicable discount rate will be
worse than an uncertainty-neutral baseline would imply.

## 2. Construction

Mirrors Hypothesis H59's own construction exactly (RESEARCH_RULES.md 0.11, method reuse — never conclusion reuse, per
0.12), substituting MNQ's own daily close (`build_daily_close`, reused from
`scripts/phase5_hypothesis_tttttt_ndx_insider_flow.py`) for gold's own monthly-resampled close:

- **Predictor**: EPU's own raw monthly level for month m (`data/external_macro/epu_monthly.csv`, already
  downloaded and boundary-checked for the XAU/USD track's own H59 — reused as a data asset, RESEARCH_RULES.md 0.11).
- **Target**: MNQ's own simple monthly return for month m+1 (last trading-day close of month m+1 vs. last
  trading-day close of month m), never the same month's own contemporaneous return.
- **Statistical test**: `block_bootstrap_correlation` (block_size=3, matching H59's own monthly-cadence
  convention).
- **Split**: dev = 2020-01-01 to 2023-12-31; validation = 2024-01-01 to 2024-12-31 (MNQ's own established
  convention; 2025 remains the permanently-spent one-shot holdout, not touched).

## 3. Decision rule (frozen)

**Gate 1 (dev)**: correlation must be NEGATIVE (r < 0) AND p < 0.05. If Gate 1 fails, the hypothesis is
NOT SUPPORTED and validation is not touched. **Gate 2 (validation)**: same rule, only if Gate 1 passes.
**Overall SUPPORTED** requires both gates to pass.

## 4. What would falsify this

A null or wrong-signed (positive) correlation on the dev block decisively falsifies this hypothesis.
Given MNQ's own monthly resolution and a ~48-month dev block, this test is disclosed in advance as having
materially less statistical power than this track's own typical daily-resolution hypotheses (n≈48 months vs.
n≈1000 days) — a real, accepted limitation of testing at a monthly-cadence predictor's own natural frequency.
