"""MNQ multi-day-extreme trigger, intraday-only hold (v22.236, MARGINAL)
-- parameter-robustness check (Part I Sec 11's own threshold-artifact
-risk discipline), per the owner's own "continue" direction (2026-09-08)
to diligence this Track B lead through the same battery MNQ_CAA1 and
XAUUSD_ARLB1 already passed. NOT a re-tuning search for a better-looking
result -- every combination below is reported regardless of outcome, and
the originally-tested parameters (3-day window, top/bottom decile,
60-day z-score window) are never replaced by a "better" one found here;
this only checks whether the finding is a stable-region result or an
isolated peak.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
BLOCK_SIZE = 5


def build_daily_ret(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["daily_ret"] = np.log(daily["rth_close"] / daily["rth_open"])
    return daily


def run_combo(daily: pd.DataFrame, cum_window: int, z_window: int, decile: float):
    cum = daily["daily_ret"].rolling(cum_window).sum()
    trailing_std = cum.shift(1).rolling(z_window, min_periods=z_window).std()
    trailing_mean = cum.shift(1).rolling(z_window, min_periods=z_window).mean()
    daily = daily.copy()
    daily["trigger_z"] = (cum.shift(1) - trailing_mean) / trailing_std
    daily = daily.dropna(subset=["trigger_z"])

    results = {}
    for start, end, label in [(DEV_START, DEV_END, "dev"), (VAL_START, VAL_END, "val")]:
        block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
        lo = block["trigger_z"].quantile(decile)
        hi = block["trigger_z"].quantile(1 - decile)
        extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)]
        signed = (extreme["daily_ret"] * -np.sign(extreme["trigger_z"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        results[label] = (len(extreme), res.point_estimate, res.p_value)
    return results


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_ret(rth)

    print(f"\n{'=' * 100}\nParameter grid: cumulative window (2/3/4 days) x z-score window (40/60/90 days), decile fixed at 0.10")
    print("=" * 100)
    for cum_window in [2, 3, 4]:
        for z_window in [40, 60, 90]:
            r = run_combo(daily, cum_window, z_window, 0.10)
            dev_n, dev_mean, dev_p = r["dev"]
            val_n, val_mean, val_p = r["val"]
            dev_sig = "*" if dev_p < 0.05 else " "
            val_sig = "*" if val_p < 0.05 else " "
            print(f"  cum={cum_window}d z_win={z_window}d: dev n={dev_n:>3} mean={dev_mean:+.6f} p={dev_p:.4f}{dev_sig}  "
                  f"val n={val_n:>3} mean={val_mean:+.6f} p={val_p:.4f}{val_sig}")

    print(f"\n{'=' * 100}\nDecile grid (3-day window, 60-day z-window fixed): 0.05 / 0.10 (original) / 0.15 / 0.20")
    print("=" * 100)
    for decile in [0.05, 0.10, 0.15, 0.20]:
        r = run_combo(daily, 3, 60, decile)
        dev_n, dev_mean, dev_p = r["dev"]
        val_n, val_mean, val_p = r["val"]
        dev_sig = "*" if dev_p < 0.05 else " "
        val_sig = "*" if val_p < 0.05 else " "
        flag = "  <- original" if decile == 0.10 else ""
        print(f"  decile={decile:.2f}: dev n={dev_n:>3} mean={dev_mean:+.6f} p={dev_p:.4f}{dev_sig}  "
              f"val n={val_n:>3} mean={val_mean:+.6f} p={val_p:.4f}{val_sig}{flag}")


if __name__ == "__main__":
    main()
