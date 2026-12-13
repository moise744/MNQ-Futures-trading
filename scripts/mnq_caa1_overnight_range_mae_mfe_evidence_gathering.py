"""Trade-level MAE/MFE analysis on the LOW-overnight-range subgroup of
MNQ_CAA1 (v22.205+ conditioning finding: this subgroup clears the full
two-gate standard at 10m/15m, both blocks independently significant,
while the HIGH-range subgroup shows no edge). Per Part I Sec 15's own
standing discipline -- a candidate's own trade-level excursion shape at
its CONDITIONAL occurrences is decisive for economic materiality.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import HIGH_VOLUME_TERCILE, compute_vol_ratio, find_absorption_tests
from mnq_continuation_after_absorption_evidence_gathering import compute_mae_mfe_continuation
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import ADR_WINDOW, build_daily_overnight_range

COST_POINTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, orange_ratio: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()
    events["trade_date"] = pd.to_datetime(events.index.date)
    events["orange_ratio"] = events["trade_date"].map(orange_ratio)
    events = events.dropna(subset=["orange_ratio"])
    threshold_lo = events["orange_ratio"].quantile(1 / 3)
    low = events[events["orange_ratio"] <= threshold_lo]

    mae_mfe = compute_mae_mfe_continuation(rth_full, low).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = mae_mfe["mfe_points"].mean(), mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"  n={len(mae_mfe):,}: MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")

    log_close = np.log(rth_full["close"])
    fwd15 = log_close.shift(-15) - log_close
    sub_fwd = fwd15.reindex(low.index).dropna()
    e = low.loc[sub_fwd.index]
    entry_price = rth_full.loc[sub_fwd.index, "close"]
    gross_points = sub_fwd * entry_price * e["test_dir"]
    net_points = gross_points - COST_POINTS
    print(f"  15m gross mean={gross_points.mean():+.3f}pt, net-of-{COST_POINTS}pt-cost mean={net_points.mean():+.3f}pt")
    res_gross = block_bootstrap_mean(gross_points.tolist(), block_size=30, n_bootstrap=3000, seed=0)
    res_net = block_bootstrap_mean(net_points.tolist(), block_size=30, n_bootstrap=3000, seed=0)
    print(f"  gross p={res_gross.p_value:.4f} [{'SIG' if res_gross.p_value < 0.05 else 'ns'}]  "
          f"net p={res_net.p_value:.4f} [{'SIG' if res_net.p_value < 0.05 else 'ns'}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()
    orange_ratio = orange["overnight_range"] / orange["orange_avg20"]

    run_block(rth, orange_ratio, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(rth, orange_ratio, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")


if __name__ == "__main__":
    main()
