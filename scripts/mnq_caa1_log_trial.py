"""Logs MNQ_CAA1 as Trial #1 against the MNQ-OHLC variant-budget ledger
(`engine/mnq_ohlc_variant_budget.py`), per the formal pre-registration at
`reports/MNQ_CAA1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md`.

The logged return_series is the VALIDATION block's own net-of-cost,
point-value return series (the genuine out-of-sample test population,
2023-2025) -- the single most decision-relevant number for this trial's
own record, distinct from the development block used to derive/confirm
the frozen construction. Run once; append-only (log_trial() has no undo).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.mnq_ohlc_variant_budget import log_trial
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_caa1_formal_psr import ASSUMED_ROUNDTURN_COST_POINTS, HORIZON, point_returns
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    val_raw = rth[(rth.index.date >= pd.Timestamp(VAL_START).date()) & (rth.index.date <= pd.Timestamp(VAL_END).date())]
    vol_thresh = val_raw["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    val_block = find_absorption_tests(val_raw, vol_thresh)
    val_events = val_block[val_block["test_dir"] != 0]

    pts_gross = point_returns(rth, val_events)
    pts_net = (pts_gross - ASSUMED_ROUNDTURN_COST_POINTS).tolist()
    net_sharpe = (sum(pts_net) / len(pts_net)) / (pd.Series(pts_net).std(ddof=1))

    trial = log_trial(
        hypothesis_id="MNQ_CAA1",
        description=(
            "Continuation after absorption at an objective level (prior RTH day's own high/low, tested "
            "by top-tercile causal 20-day volume within a 10% volatility-scaled tolerance without "
            "breaking; entry at the test bar's own close in the SAME direction as the test; 15-minute "
            "fixed time exit). Formal Gate1/Gate2 pre-registration per "
            "reports/MNQ_CAA1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md. Construction frozen from "
            "Discovery-phase work v22.6-v22.10 (RESEARCH_RULES.md), unmodified. Classified PROMISING/EXPLORATORY "
            "(PBO/CPCV not yet run; net-of-cost significance established pooled but not independently "
            "per block)."
        ),
        parameters={
            "tolerance_fraction": 0.10,
            "volume_tercile": HIGH_VOLUME_TERCILE,
            "horizon_minutes": HORIZON,
            "assumed_roundturn_cost_points": ASSUMED_ROUNDTURN_COST_POINTS,
            "development_period": "2020-01-01/2022-12-31",
            "validation_period": f"{VAL_START}/{VAL_END}",
            "direction": "continuation",
        },
        fold_or_split="validation (2023-2025), out-of-sample vs. dev-derived frozen construction",
        phase="formal_gate1_gate2",
        n_bets=len(pts_net),
        sharpe_ratio=float(net_sharpe),
        return_series=pts_net,
        return_series_horizon="15-minute, net of 1.5pt assumed round-turn cost, points per bet",
    )
    print(f"Logged trial_id={trial.trial_id}, hypothesis_id={trial.hypothesis_id}, "
          f"n_bets={trial.n_bets}, sharpe_ratio={trial.sharpe_ratio:.4f}")
    print(f"Log file: {Path('reports/mnq_ohlc_variant_budget_log.jsonl').resolve()}")


if __name__ == "__main__":
    main()
