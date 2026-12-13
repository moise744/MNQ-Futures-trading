"""Phase 7 -- Hypothesis JJJ execution layer, holding-period comparison.
Tests whether extending the 1-day hold to 2/3/5 days captures more of the
dollar-strength effect. NOT logged against the variant budget.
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
HOLDING_PERIODS = [1, 2, 3, 5]
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ {DEV_START} -> {DEV_END}...")
    minute = load_continuous_front_month(start=DEV_START, end=DEV_END, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()

    # H43-H47/FFF/GGG/JJJ own contemporaneous convention: 1-day case = close.diff() (no shift).
    # N-day hold extends the SAME starting point forward: close[i+N-2] - close[i-1].
    for h in HOLDING_PERIODS:
        merged[f"fwd_return_{h}d"] = merged["close"].shift(1 - h) - merged["close"].shift(1)

    valid = merged.dropna(subset=["dollar_change"]).reset_index(drop=True)
    trade_side = -np.sign(valid["dollar_change"])

    print("\n" + "=" * 80)
    print("HOLDING-PERIOD COMPARISON")
    print("=" * 80)
    results = []
    for h in HOLDING_PERIODS:
        col = f"fwd_return_{h}d"
        sub_h = valid.dropna(subset=[col])
        signed = (trade_side.loc[sub_h.index] * sub_h[col])
        boot = block_bootstrap_mean(signed.tolist(), block_size=max(1, h), n_bootstrap=2000, seed=0)
        sr = sharpe_ratio(signed.tolist())
        per_day = boot.point_estimate / h
        results.append({"h": h, "n": len(sub_h), "mean": boot.point_estimate, "per_day": per_day,
                        "p": boot.p_value, "sharpe": sr})
        print(f"  {h}-day hold: n={len(sub_h):5d}  mean_return={boot.point_estimate:+.4f}  "
              f"mean_per_day={per_day:+.4f}  p={boot.p_value:.4f}  Sharpe={sr:+.4f}")

    baseline = results[0]
    print("\n" + "=" * 80)
    print("SUMMARY (vs 1-day baseline)")
    print("=" * 80)
    for r in results[1:]:
        print(f"  {r['h']}-day: per-day mean {'IMPROVES' if r['per_day']>baseline['per_day'] else 'WORSENS'} "
              f"({baseline['per_day']:+.4f} -> {r['per_day']:+.4f}), "
              f"Sharpe {'IMPROVES' if r['sharpe']>baseline['sharpe'] else 'WORSENS'} "
              f"({baseline['sharpe']:+.4f} -> {r['sharpe']:+.4f})")


if __name__ == "__main__":
    main()
