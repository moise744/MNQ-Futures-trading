"""Robustness / parameter-perturbation check on the continuation-after-
absorption candidate (v22.7-v22.8, PROMISING/EXPLORATORY), per Part I
Sec 11's own threshold-artifact-risk discipline: a strong candidate
should not depend on one improbably precise parameter choice. The
original construction used a single, once-chosen combination (10%
tolerance fraction, top-tercile volume threshold). This script perturbs
both parameters across a small grid and checks whether the 15-minute
continuation signal (the one horizon that cleared significance in the
original two-gate test) survives reasonable neighboring choices, on the
full 2020-2025 sample (pooled) -- out-of-sample generalization is
already separately established by the dev/validation two-gate pass
(v22.7) and the year-by-year replication (v22.8); this check is
specifically about parameter sensitivity, not period generalization.

Grid: TOLERANCE_FRACTION in {0.05, 0.10 (original), 0.15, 0.20} x
HIGH_VOLUME_TERCILE in {0.50 (top half), 0.667 (original, top tercile),
0.75 (top quartile)}, 12 combinations total.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
BLOCK_SIZE = 30
TOLERANCE_GRID = [0.05, 0.10, 0.15, 0.20]
VOLUME_TERCILE_GRID = [0.50, 2 / 3, 0.75]


def compute_vol_ratio(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    vol_avg = rth["volume"].rolling(20 * 390, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    return rth


def find_absorption_tests(rth: pd.DataFrame, vol_thresh: float, tolerance_fraction: float) -> pd.DataFrame:
    rth = rth.copy()
    prior_range = rth["prior_day_high"] - rth["prior_day_low"]
    tol = prior_range * tolerance_fraction

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    phi, plo = rth["prior_day_high"].to_numpy(), rth["prior_day_low"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    tested_res_today, tested_sup_today = set(), set()
    test_dir = np.zeros(len(rth), dtype=int)

    for i in range(len(rth)):
        if np.isnan(phi[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]):
            continue
        if vol_ratio[i] < vol_thresh:
            continue
        d = dates[i]
        if (phi[i] - tol_arr[i]) <= highs[i] < phi[i] and d not in tested_res_today:
            test_dir[i] = 1
            tested_res_today.add(d)
        if plo[i] < lows[i] <= (plo[i] + tol_arr[i]) and d not in tested_sup_today:
            test_dir[i] = -1
            tested_sup_today.add(d)

    rth["test_dir"] = test_dir
    return rth


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)
    log_close = np.log(rth["close"])

    print(f"\nParameter-perturbation grid, continuation direction, horizon={HORIZON}m, pooled 2020-2025\n")
    print(f"{'tol_frac':>10} {'vol_tercile':>12} {'n_events':>10} {'mean_ret':>12} {'p':>8} {'sig':>6} {'MFE/MAE':>8}")

    for tol_frac in TOLERANCE_GRID:
        for vol_tercile in VOLUME_TERCILE_GRID:
            vol_thresh = rth["vol_ratio"].dropna().quantile(vol_tercile)
            marked = find_absorption_tests(rth, vol_thresh, tol_frac)
            events = marked[marked["test_dir"] != 0]
            if len(events) < 100:
                print(f"{tol_frac:>10.2f} {vol_tercile:>12.3f} {len(events):>10} -- too few events, skipping")
                continue

            fwd = log_close.shift(-HORIZON) - log_close
            sub_fwd = fwd.reindex(events.index).dropna()
            e = events.loc[sub_fwd.index]
            signed = sub_fwd * e["test_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "YES" if res.p_value < 0.05 else "no"

            # Quick MAE/MFE ratio for this grid cell (15-min horizon, same convention as parent screen).
            highs, lows, closes = rth["high"], rth["low"], rth["close"]
            idx_pos = {ts: i for i, ts in enumerate(rth.index)}
            n = len(rth)
            mfe_l, mae_l = [], []
            for ts, row in e.iterrows():
                pos = idx_pos.get(ts)
                if pos is None or pos + 1 >= n:
                    continue
                entry_price = closes.iloc[pos]
                end_pos = min(pos + HORIZON, n - 1)
                wh, wl = highs.iloc[pos + 1:end_pos + 1], lows.iloc[pos + 1:end_pos + 1]
                if len(wh) == 0:
                    continue
                if row["test_dir"] == 1:
                    mfe_l.append(wh.max() - entry_price); mae_l.append(entry_price - wl.min())
                else:
                    mfe_l.append(entry_price - wl.min()); mae_l.append(wh.max() - entry_price)
            ratio = (np.mean(mfe_l) / np.mean(mae_l)) if mae_l and np.mean(mae_l) > 0 else float("nan")

            print(f"{tol_frac:>10.2f} {vol_tercile:>12.3f} {len(events):>10,} {res.point_estimate:>+12.6f} "
                  f"{res.p_value:>8.4f} {sig:>6} {ratio:>8.3f}")

    print("\nOriginal construction: tol_frac=0.10, vol_tercile=0.667 (top tercile).")
    print("Interpretation: look for sign flips or a collapse to near-zero away from the original cell --")
    print("a robust mechanism should show a positive sign and a favorable-or-near-parity MFE/MAE ratio")
    print("across most of this grid, not only at the exact originally-chosen combination.")


if __name__ == "__main__":
    main()
