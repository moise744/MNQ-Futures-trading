"""Stage 2 deep-dive (RESEARCH_RULES.md 0.14): does VIX's own already-validated
forward-range-forecasting power (Hypothesis XXXX, full RTH session) vary
across specific intraday windows -- is it stronger in the opening hour,
midday, or the close?

NOT a new Stage 1 hypothesis -- budget-free, a characterization of an
already-validated finding, matching this project's own established
precedent (e.g. the XXXX year-breakdown diagnostic).

Reuses XXXX's own already-verified next-available-trading-day VIX->range
alignment (RESEARCH_RULES.md 0.11), only the RANGE computation is restricted to a
specific intraday window instead of the full RTH session.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, build_panel, zscore

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)

WINDOWS = {
    "Full RTH (09:30-16:00, XXXX's own baseline)": (time(9, 30), time(16, 0)),
    "Opening hour (09:30-10:30)": (time(9, 30), time(10, 30)),
    "Midday (10:30-14:30)": (time(10, 30), time(14, 30)),
    "Closing 90min (14:30-16:00)": (time(14, 30), time(16, 0)),
    "First 30 min (09:30-10:00)": (time(9, 30), time(10, 0)),
    "Last 30 min (15:30-16:00)": (time(15, 30), time(16, 0)),
}


def build_windowed_range(rth: pd.DataFrame, start: time, end: time) -> pd.Series:
    """max(high)-min(low) restricted to bars within [start, end) on each
    trading_date -- the day's own realized range for that sub-window
    only."""
    w = rth[(rth["ny_time"] >= start) & (rth["ny_time"] < end)]
    g = w.groupby("trading_date")
    return g["high"].max() - g["low"].min()


def fit_and_report(vix: pd.DataFrame, daily_range: pd.Series, label: str):
    panel = build_panel(vix, daily_range)
    panel["vix_date"] = pd.to_datetime(panel["vix_date"])
    dev = panel[panel["vix_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    if len(dev) < 30:
        print(f"  {label}: too few observations (n={len(dev)})")
        return None

    mean, std = dev["vix_close"].mean(), dev["vix_close"].std()
    x_z = zscore(dev["vix_close"], mean, std)
    X = sm.add_constant(pd.DataFrame({"vix_close_z": x_z}))
    model = sm.OLS(dev["fwd_rth_range"].to_numpy(), X).fit()
    r = np.corrcoef(x_z, dev["fwd_rth_range"])[0, 1]
    print(f"  {label}: n={len(dev)}  r={r:+.4f}  R²={model.rsquared:.4f}  "
          f"coef={model.params['vix_close_z']:+.4f}  p={model.pvalues['vix_close_z']:.6f}  "
          f"mean_range={dev['fwd_rth_range'].mean():.3f}pt")
    return {"n": len(dev), "r": r, "r2": model.rsquared, "p": model.pvalues["vix_close_z"],
            "mean_range": dev["fwd_rth_range"].mean()}


def _self_test():
    # A synthetic day with bars only in the morning window must produce a
    # windowed range using ONLY those bars, not the full day.
    idx = pd.to_datetime(["2023-01-02", "2023-01-02", "2023-01-02", "2023-01-02"])
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * 4,
        "ny_time": [time(9, 30), time(9, 45), time(11, 0), time(15, 45)],
        "high": [100.0, 105.0, 110.0, 95.0],
        "low": [99.0, 100.0, 108.0, 94.0],
    }, index=idx)
    morning = build_windowed_range(rth, time(9, 30), time(10, 30))
    # only the first 2 bars (09:30, 09:45) qualify -> range = 105-99 = 6.0
    assert abs(morning.iloc[0] - 6.0) < 1e-9, morning
    full = build_windowed_range(rth, time(9, 30), time(16, 0))
    # all 4 bars qualify -> range = 110-94 = 16.0
    assert abs(full.iloc[0] - 16.0) < 1e-9, full
    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)

    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    print(f"\n{'='*90}\nVIX-LEVEL -> FORWARD-RANGE PREDICTIVE POWER, BY INTRADAY WINDOW (dev block 2020-2023)\n{'='*90}")
    results = {}
    for label, (start, end) in WINDOWS.items():
        daily_range = build_windowed_range(rth, start, end)
        res = fit_and_report(vix_bounded, daily_range, label)
        results[label] = res

    print(f"\n{'='*90}\nSUMMARY -- R² by window, sorted highest to lowest\n{'='*90}")
    valid = {k: v for k, v in results.items() if v is not None}
    for label, res in sorted(valid.items(), key=lambda kv: -kv[1]["r2"]):
        print(f"  {res['r2']:.4f}  R²  --  {label}  (p={res['p']:.6f}, mean range={res['mean_range']:.2f}pt)")


if __name__ == "__main__":
    main()
