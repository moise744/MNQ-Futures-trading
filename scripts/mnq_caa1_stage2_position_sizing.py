"""Stage 2 strategy-engineering work on MNQ_CAA1: position sizing and
implied capital, per Part II Sec II.9 ("required capital is an OUTPUT of
this stage, never an input") and Sec II.1 ("capital affordability plays
no role in whether a hypothesis is proposed... determined AFTER a
mechanism survives Stage 1").

Motivation: the two prior Stage 2 exit-method tests (fixed-point stop,
v22.15; structural stop, v22.16) both showed that an in-trade stop
REDUCES net expectancy for this specific candidate -- the pure 15-minute
time exit (no stop) remains the best method found. That leaves the
disclosed tail-risk concern (an uncapped single-trade loss within the
15-minute window; dev-block max MAE observed was 241.5 points) genuinely
unresolved by the exit method itself. This script characterizes that
tail explicitly and computes the IMPLIED capital requirement to trade
this candidate at a disclosed, standard risk-per-trade convention,
rather than imposing a capital figure and testing whether the strategy
fits it.

Explicitly an ENGINEERING-JUDGEMENT convention, not evidence (Part VI):
1% of account equity risked per trade against a "reasonable worst case"
defined as the 95th percentile of the empirical MAE distribution -- a
disclosed choice, not a claim that no trade can ever exceed it (the
empirical max, 241.5 points, is over 3x the 95th percentile, a genuine,
disclosed residual tail risk that this convention does not eliminate).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_caa1_stage2_exit_comparison import event_paths
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
POINT_VALUE_USD = 2.0  # MNQ contract multiplier
RISK_PER_TRADE_PCT = 0.01  # 1% of account equity -- disclosed convention, not a requirement
TAIL_PERCENTILE = 0.95
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    def get_events(start, end):
        raw_block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
        vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        marked = find_absorption_tests(raw_block, vol_thresh)
        return marked[marked["test_dir"] != 0]

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        events = get_events(start, end)
        paths = event_paths(rth, events, HORIZON)
        maes = np.array([p["final_mae"] for p in paths if not np.isnan(p["final_mae"])])

        print(f"\n{'='*78}\n{label} (n={len(maes):,})\n{'='*78}")
        for pct in [50, 75, 90, 95, 99]:
            print(f"  MAE p{pct}: {np.percentile(maes, pct):7.2f} pts  (${np.percentile(maes, pct) * POINT_VALUE_USD:8.2f}/contract)")
        print(f"  MAE max:  {maes.max():7.2f} pts  (${maes.max() * POINT_VALUE_USD:8.2f}/contract)  "
              f"[{maes.max() / np.percentile(maes, TAIL_PERCENTILE * 100):.1f}x the p{int(TAIL_PERCENTILE*100)}]")

        tail_loss_usd = np.percentile(maes, TAIL_PERCENTILE * 100) * POINT_VALUE_USD
        implied_capital = tail_loss_usd / RISK_PER_TRADE_PCT
        print(f"\n  Convention: risk {RISK_PER_TRADE_PCT:.0%} of equity per trade against the "
              f"p{int(TAIL_PERCENTILE*100)} MAE (${tail_loss_usd:.2f}) as 'reasonable worst case' -- 1 contract.")
        print(f"  IMPLIED account size for 1 MNQ contract per signal: ${implied_capital:,.0f}")
        print(f"  Residual disclosed risk: the empirical MAX MAE (${maes.max()*POINT_VALUE_USD:.2f}) would consume "
              f"{maes.max()*POINT_VALUE_USD/implied_capital:.1%} of this account if realized -- "
              f"NOT covered by the {RISK_PER_TRADE_PCT:.0%} convention.")

    print(f"\n{'='*78}\nDiscovery-phase Stage 2 conclusion (not a new formal trial)")
    print("=" * 78)
    print("Capital figure is an OUTPUT of this analysis (Part II Sec II.9), computed from the mechanism's")
    print("own empirical MAE distribution -- not an input constraint imposed on the mechanism. The risk-per-")
    print("trade percentage and tail percentile are disclosed engineering-judgement conventions (Part VI),")
    print("not evidence, and are adjustable by the owner.")


if __name__ == "__main__":
    main()
