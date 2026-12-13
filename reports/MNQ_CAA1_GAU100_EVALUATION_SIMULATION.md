# MNQ_CAA1 GAU100 Evaluation Simulation — "Try It To See"

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.159)
**Status:** Stage 3 deployment-environment simulation on an already-registered candidate (`MNQ_CAA1`, MNQ-OHLC Trial #1). Not a hypothesis test. No variant budget consumed.

## 1. What this does

Direct owner follow-up to the Earn2Trade deep-check (v22.158, which found `MNQ_CAA1` dollar-figure-compatible with GAU100 but never simulated an actual evaluation attempt). This walks `MNQ_CAA1`'s own real historical daily P&L (`reports/mnq_caa1_daily_pnl_2020_2025.csv`, 1,185 active trading days, 2020-2025) forward from **every possible historical starting day** — 1,185 separate simulated evaluation attempts, not one cherry-picked window — applying GAU100's own rules at each step: daily loss limit $2,200, EOD trailing drawdown $3,500, profit target $6,000. A run PASSES the moment cumulative P&L first reaches $6,000; it FAILS the moment either limit is breached; otherwise it's INCOMPLETE (the 2020-2025 sample ran out before either happened).

**Disclosed assumption**: uses a pure trailing-peak drawdown (the running maximum of cumulative P&L since the evaluation's own start) — the more conservative of the two common trailing-drawdown conventions (vs. one that floors at the starting balance once profitable), appropriate for a genuinely deep check. `scripts/mnq_caa1_gau100_evaluation_simulation.py`.

## 2. Result — risk-safe, but impractically slow at the position size the strategy's own risk convention calls for

### At 1 contract (the original, risk-derived sizing — RESEARCH_RULES.md v22.33's own 1%-risk-against-the-catastrophic-stop convention)

| Outcome | Count | % |
|---|---|---|
| PASS | 168 | 14.2% |
| FAIL (daily loss limit) | 0 | 0.0% |
| FAIL (EOD trailing drawdown) | 0 | 0.0% |
| INCOMPLETE (ran out of data) | 1,017 | 85.8% |

**Zero risk-limit breaches across all 1,185 simulated attempts** — confirms and strengthens v22.158's own dollar-figure finding: at 1 contract, `MNQ_CAA1` never comes close to failing a GAU100 account on risk grounds. The consistency rule is also never violated among PASS runs (worst single-day share of total profit at the pass point: 15.2%, well under the 30% limit).

**But only 14.2% of possible start dates reach the $6,000 profit target within the available 6-year sample at all** — among those that do, the median time-to-pass is **936 trading days (≈3.7 years)**. This directly reflects `MNQ_CAA1`'s own already-documented shape (RESEARCH_RULES.md v22.36): a small, selective, grind-it-out edge (mean $5.08/trade, ~1.19 signals/active day) — exactly the intended shape for a scalp candidate, but far too slow to realistically complete a prop-firm evaluation, which is a monthly-subscription product, not a one-time fee. **At an approximate $315-350/month subscription (the researched range for a $100K-tier product, engineering-judgment estimate, not exactly confirmed for GAU100 specifically), 3.7 years of subscription payments totals roughly $14,000-$15,600 — more than double the $6,000 profit target itself, before any funded-stage payout begins.**

### At 2 contracts (illustrative — still within GAU100's own 12-contract cap)

| Outcome | Count | % |
|---|---|---|
| PASS | 600 | 50.6% |
| FAIL (daily loss limit) | 440 | 37.1% |
| FAIL (EOD trailing drawdown) | 0 | 0.0% |
| INCOMPLETE | 145 | 12.2% |

Doubling size roughly halves the time-to-pass (median 472 trading days ≈ 1.9 years, ≈$7,000-$7,900 in subscription fees over that period) — but now **37.1% of simulated evaluation attempts fail outright on the daily loss limit**. This traces to a single specific historical episode (2023-08-16, `MNQ_CAA1`'s own worst 1-contract day at −$1,110.16, which becomes −$2,220.32 at 2 contracts — just over GAU100's $2,200 limit) recurring within many still-in-progress evaluation windows, since those windows run for so long (median ~472-936 days) that a large fraction of them are still active when that single bad day occurs. The trailing drawdown limit still never breaches even at 2×.

## 3. Interpretation

This meaningfully qualifies, without reversing, v22.158's own "deployable at GAU100+" conclusion:

- **On pure risk-limit compliance**: `MNQ_CAA1` is genuinely excellent at 1 contract (zero breaches across 1,185 simulated attempts) and still workable at 2 contracts (0% trailing-drawdown breach, though a real daily-limit-breach risk appears).
- **On practical viability as an evaluation product**: at 1 contract, the strategy's own edge is too slow to realistically clear a $6,000 profit target within a timeframe that makes subscription-based evaluation economically sensible — the accumulated subscription cost alone would exceed the profit target several times over before completion, in the median case. At 2 contracts, completion time becomes more reasonable (under 2 years median) but at a now-material (37%) risk of an outright evaluation failure from ordinary trade-outcome variance, requiring a reset (additional fee) and starting over.

**This is a genuinely new, disclosed finding this deep check surfaced**: `MNQ_CAA1`'s own well-established statistical edge and its own well-established risk-safety do not automatically imply it is a *practical* fit for a subscription-based evaluation product — profit-target completion SPEED, not risk-limit compliance, turns out to be the binding constraint here, and it was not examined in v22.158's own dollar-figure-only check.

## 4. Honest bottom line

`MNQ_CAA1` is not a strong fit for Earn2Trade's GAU100 evaluation in its current, risk-derived 1-contract form — not because of any risk-limit concern, but because its own modest per-trade edge would take years, on average, to clear the profit target, during which recurring subscription fees would very plausibly exceed the target itself. A 2-contract version completes meaningfully faster but introduces a real (37%, historically) chance of an outright evaluation failure. Neither sizing choice is a clean, confident fit — this is disclosed honestly as a genuine, not-yet-resolved tension between this candidate's own validated statistical properties and this specific deployment vehicle's own commercial structure, not a flaw in the underlying research.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Stage 3 deployment simulation on an already-registered candidate.
