"""GAU100 evaluation-pass simulation for MNQ_CAA1, following up on the
Earn2Trade deployment deep-check (RESEARCH_RULES.md v22.158), which found
MNQ_CAA1 compatible with GAU100+ on a pure dollar-figure basis (its own
worst historical day never breaches GAU100's $2,200 daily limit or
$3,500 EOD trailing drawdown) but did not simulate an actual evaluation
walk. This does: starting from EVERY possible historical trading day in
MNQ_CAA1's own 1,185-day active-trading-day record (2020-2025, 1
contract, using the ALREADY-VALIDATED Stage 2 execution rules --
15-minute time exit + 276.04pt/$552.08 catastrophic stop, per
RESEARCH_RULES.md v22.33/36), walks forward day by day tracking cumulative P&L,
running peak, and per-day P&L against GAU100's own rules:

- Daily loss limit: $2,200 (fail if any single day's net P&L <= -$2,200)
- EOD trailing drawdown: $3,500 (fail if cum P&L - running peak <= -$3,500)
- Profit target: $6,000 (evaluation passes once cumulative P&L first
  reaches this level without an intervening fail)

Disclosed assumption, since Earn2Trade's own exact trailing-drawdown
mechanic (whether it floors at the starting balance once profitable, or
trails purely off the running peak indefinitely) was not confirmed in
the rules research behind v22.158: this uses a PURE trailing peak (the
running maximum of cumulative P&L since the evaluation's own start,
which can be 0 on day 1) -- the more conservative of the two common
conventions (a floor-at-breakeven design would only make breaching
harder, since it stops the drawdown limit from trailing down after a
loss below breakeven -- wait, a floor would make the ceiling for
FAILURE more generous once profitable, i.e. LESS conservative; a pure
trailing design is therefore the harder, more conservative test of the
two, appropriate for a "deep check").

Also computes, for every historical starting day that leads to a PASS,
the Maintain-Consistency check (no single day's own net P&L >= 30% of
the total cumulative profit at the moment the evaluation is passed).

Runs both at 1 contract (the original, risk-derived sizing convention)
and 2 contracts (an illustrative faster-completion scenario, still
within GAU100's own 12-contract limit) for comparison.

Not a hypothesis test -- Stage 3 deployment-environment simulation on
an already-validated, already-registered candidate (MNQ_CAA1, MNQ-OHLC
Trial #1). No variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

DAILY_LOSS_LIMIT = 2200.0
EOD_TRAILING_DD = 3500.0
PROFIT_TARGET = 6000.0
CONSISTENCY_MAX_FRACTION = 0.30


def simulate_from(daily_pnl: np.ndarray, start_idx: int, contracts: int):
    """Walk forward from start_idx. Returns a dict describing the outcome."""
    cum = 0.0
    peak = 0.0
    day_pnls = []
    for j in range(start_idx, len(daily_pnl)):
        day_pnl = daily_pnl[j] * contracts
        cum += day_pnl
        day_pnls.append(day_pnl)

        if day_pnl <= -DAILY_LOSS_LIMIT:
            return {"outcome": "FAIL_DAILY_LIMIT", "days": j - start_idx + 1, "cum_at_end": cum}

        peak = max(peak, cum)
        drawdown = cum - peak
        if drawdown <= -EOD_TRAILING_DD:
            return {"outcome": "FAIL_TRAILING_DD", "days": j - start_idx + 1, "cum_at_end": cum}

        if cum >= PROFIT_TARGET:
            worst_single_day_share = max(day_pnls) / cum if cum > 0 else float("nan")
            consistency_ok = worst_single_day_share < CONSISTENCY_MAX_FRACTION
            return {
                "outcome": "PASS",
                "days": j - start_idx + 1,
                "cum_at_end": cum,
                "worst_day_share_of_profit": worst_single_day_share,
                "consistency_rule_ok": consistency_ok,
            }

    return {"outcome": "INCOMPLETE_END_OF_SAMPLE", "days": len(daily_pnl) - start_idx, "cum_at_end": cum}


def run_all_starts(daily_pnl: np.ndarray, contracts: int, label: str):
    print(f"\n{'=' * 90}\nGAU100 evaluation simulation, {label} ({contracts} contract{'s' if contracts > 1 else ''})\n{'=' * 90}")
    outcomes = [simulate_from(daily_pnl, i, contracts) for i in range(len(daily_pnl))]
    n = len(outcomes)
    n_pass = sum(1 for o in outcomes if o["outcome"] == "PASS")
    n_fail_daily = sum(1 for o in outcomes if o["outcome"] == "FAIL_DAILY_LIMIT")
    n_fail_dd = sum(1 for o in outcomes if o["outcome"] == "FAIL_TRAILING_DD")
    n_incomplete = sum(1 for o in outcomes if o["outcome"] == "INCOMPLETE_END_OF_SAMPLE")

    print(f"  Total simulated evaluation starts: {n:,} (one per historical active trading day)")
    print(f"  PASS: {n_pass:,} ({n_pass/n:.1%})")
    print(f"  FAIL (daily loss limit breached): {n_fail_daily:,} ({n_fail_daily/n:.1%})")
    print(f"  FAIL (EOD trailing drawdown breached): {n_fail_dd:,} ({n_fail_dd/n:.1%})")
    print(f"  INCOMPLETE (ran out of historical data before pass/fail): {n_incomplete:,} ({n_incomplete/n:.1%})")

    pass_days = [o["days"] for o in outcomes if o["outcome"] == "PASS"]
    if pass_days:
        print(f"  Days-to-pass among PASS runs: min={min(pass_days)}, median={np.median(pass_days):.0f}, "
              f"max={max(pass_days)}, mean={np.mean(pass_days):.1f}")
        consistency_fails = sum(1 for o in outcomes if o["outcome"] == "PASS" and not o["consistency_rule_ok"])
        print(f"  Of PASS runs, consistency-rule VIOLATIONS (single day >= 30% of total profit at pass point): "
              f"{consistency_fails:,} ({consistency_fails/len(pass_days):.1%})")
        worst_shares = sorted([o["worst_day_share_of_profit"] for o in outcomes if o["outcome"] == "PASS"], reverse=True)[:5]
        print(f"  Top-5 worst single-day-share-of-profit among PASS runs: {[f'{s:.1%}' for s in worst_shares]}")

    fail_days_dd = [o["days"] for o in outcomes if o["outcome"] == "FAIL_TRAILING_DD"]
    if fail_days_dd:
        print(f"  Days-to-fail (trailing DD) among those failures: min={min(fail_days_dd)}, "
              f"median={np.median(fail_days_dd):.0f}")


def main():
    daily = pd.read_csv("reports/mnq_caa1_daily_pnl_2020_2025.csv")
    daily_pnl = daily["net_pnl_usd"].to_numpy()
    print(f"Loaded {len(daily_pnl):,} active trading days of MNQ_CAA1 daily P&L (2020-2025, 1-contract baseline).")

    run_all_starts(daily_pnl, contracts=1, label="1 contract (original risk-derived sizing)")
    run_all_starts(daily_pnl, contracts=2, label="2 contracts (illustrative, still within GAU100's 12-contract cap)")

    print(f"\n{'=' * 90}\nConclusion")
    print("=" * 90)
    print("Every possible historical start date treated as a separate simulated evaluation attempt --")
    print("not a single cherry-picked window. Disclosed assumption: pure trailing peak drawdown (the more")
    print("conservative of two common trailing-DD conventions), per this script's own module docstring.")


if __name__ == "__main__":
    main()
