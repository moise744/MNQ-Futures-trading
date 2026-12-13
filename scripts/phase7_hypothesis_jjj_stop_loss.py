"""Phase 7 -- Hypothesis JJJ execution layer, intraday stop-loss
comparison. NOT logged against the variant budget.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_mean

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VOL_WINDOW = 20
STOP_MULTIPLES = [1.0, 1.5, 2.0]
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ {DEV_START} -> {DEV_END}...")
    minute = load_continuous_front_month(start=DEV_START, end=DEV_END, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last", "high": "max", "low": "min"}).dropna().reset_index()
    daily.columns = ["date", "close", "high", "low"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()
    daily["_r"] = daily["close"].diff()
    daily["realized_vol"] = daily["_r"].rolling(VOL_WINDOW).std().shift(1)

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    merged["prior_close"] = merged["close"].shift(1)
    merged["mnq_return"] = merged["close"] - merged["prior_close"]

    valid = merged.dropna(subset=["dollar_change", "mnq_return", "realized_vol", "prior_close"]).reset_index(drop=True)
    valid = valid[valid["realized_vol"] > 0].reset_index(drop=True)
    print(f"n={len(valid)}")

    trade_side = -np.sign(valid["dollar_change"])
    baseline_signed = trade_side * valid["mnq_return"]
    boot_base = block_bootstrap_mean(baseline_signed.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    sr_base = sharpe_ratio(baseline_signed.tolist())
    print(f"\nNO-STOP BASELINE: mean={boot_base.point_estimate:+.4f}  p={boot_base.p_value:.4f}  Sharpe={sr_base:+.4f}")

    print("\n" + "=" * 80)
    print("STOP-LOSS COMPARISON")
    print("=" * 80)
    for mult in STOP_MULTIPLES:
        stop_dist = mult * valid["realized_vol"]
        is_long = trade_side > 0
        is_short = trade_side < 0
        long_stop_level = valid["prior_close"] - stop_dist
        short_stop_level = valid["prior_close"] + stop_dist
        long_stopped = is_long & (valid["low"] <= long_stop_level)
        short_stopped = is_short & (valid["high"] >= short_stop_level)

        stopped = long_stopped | short_stopped
        exit_price = valid["close"].copy()
        exit_price[long_stopped] = long_stop_level[long_stopped]
        exit_price[short_stopped] = short_stop_level[short_stopped]

        stopped_signed_return = trade_side * (exit_price - valid["prior_close"])
        boot = block_bootstrap_mean(stopped_signed_return.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        sr = sharpe_ratio(stopped_signed_return.tolist())
        pct_stopped = 100 * stopped.mean()
        print(f"  {mult}x realized_vol stop: mean={boot.point_estimate:+.4f}  p={boot.p_value:.4f}  "
              f"Sharpe={sr:+.4f}  stopped_out={pct_stopped:.1f}%  "
              f"vs baseline Sharpe {'IMPROVES' if sr > sr_base else 'WORSENS'} ({sr_base:+.4f} -> {sr:+.4f})")


if __name__ == "__main__":
    main()
