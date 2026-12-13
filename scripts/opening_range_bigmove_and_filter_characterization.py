"""Stage 2 characterization (RESEARCH_RULES.md 0.14, budget-free): three questions
about the already-SUPPORTED Hypothesis SSSSS (opening 30-min range ->
rest-of-day range) directly named by the owner:

(1) Can the opening range tell us when MNQ is likely to make a BIG move
    specifically (not just the average relationship already established)?
    -- quantile/tail analysis: does a high opening-range day meaningfully
    raise the PROBABILITY of an extreme (top-quartile) rest-of-day range?
(2) Can it tell us when NOT to trade? -- a binary opening-range filter
    applied to the already-validated Monday-RTH and H_S strategies,
    mirroring the VIX binary-filter methodology exactly (RESEARCH_RULES.md 0.11).
(3) Does it help identify the best time window to scalp? -- does
    opening_range's own predictive power for DIFFERENT rest-of-day
    sub-windows (not just the full afternoon) vary, mirroring the VIX
    intraday-window analysis.

All budget-free Stage 2 work on already-validated findings (XXXX, SSSSS,
Monday-RTH, H_S) -- no new Stage 1 hypothesis, no variant-budget cost.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.features.significance import block_bootstrap_mean
from scripts.intraday_early_range_persistence_evidence_gathering import OPENING_END, build_panel as build_opening_panel
from scripts.monday_rth_vix_binary_filter_engineering import (
    SAMPLE_END as MONDAY_SAMPLE_END, SAMPLE_START as MONDAY_SAMPLE_START, build_monday_trades, max_drawdown, sharpe,
)
from scripts.hs_vix_scaled_sizing_engineering import (
    SAMPLE_END as HS_SAMPLE_END, SAMPLE_START as HS_SAMPLE_START, build_hs_atr_trades,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_END = date(2023, 12, 31)


def build_windowed_range(rth: pd.DataFrame, start: time, end: time) -> pd.Series:
    w = rth[(rth["ny_time"] >= start) & (rth["ny_time"] < end)]
    g = w.groupby("trading_date")
    return g["high"].max() - g["low"].min()


# ---------------------------------------------------------------------------
# (1) Big-move / tail analysis
# ---------------------------------------------------------------------------

def bigmove_analysis(panel: pd.DataFrame):
    print(f"\n{'='*90}\n(1) BIG-MOVE / TAIL ANALYSIS: does a high opening range raise the PROBABILITY of an "
          f"extreme rest-of-day range?\n{'='*90}")
    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].copy()
    q_open = dev["opening_range"].quantile([0.25, 0.5, 0.75])
    q_rest_top = dev["rest_range"].quantile(0.75)  # "big move" = top quartile of rest-of-day range
    print(f"  Opening-range quartiles (dev): 25%={q_open[0.25]:.2f}  50%={q_open[0.5]:.2f}  75%={q_open[0.75]:.2f}")
    print(f"  'Big move' threshold (top quartile of rest_range, dev): {q_rest_top:.2f}pt")

    dev["open_quartile"] = pd.qcut(dev["opening_range"], 4, labels=["Q1 (smallest)", "Q2", "Q3", "Q4 (largest)"])
    for q in ["Q1 (smallest)", "Q2", "Q3", "Q4 (largest)"]:
        sub = dev[dev["open_quartile"] == q]
        p_big = (sub["rest_range"] >= q_rest_top).mean()
        print(f"    Opening range {q}: n={len(sub)}  P(rest_range in top quartile) = {100*p_big:.1f}%  "
              f"(baseline would be 25.0% if uninformative)")


# ---------------------------------------------------------------------------
# (2) Binary opening-range filter on Monday-RTH / H_S
# ---------------------------------------------------------------------------

def filter_bootstrap(net_pts: np.ndarray, filter_mask: np.ndarray, n_bootstrap: int = 5000, seed: int = 0):
    n = len(net_pts)
    rng = np.random.default_rng(seed)
    sharpe_diffs = np.empty(n_bootstrap)
    total_diffs = np.empty(n_bootstrap)
    for i in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        all_pts = net_pts[idx]
        mask = filter_mask[idx]
        filt_pts = all_pts[mask]
        sharpe_all = all_pts.mean() / all_pts.std() if all_pts.std() > 0 else 0.0
        sharpe_filt = filt_pts.mean() / filt_pts.std() if len(filt_pts) > 1 and filt_pts.std() > 0 else 0.0
        sharpe_diffs[i] = sharpe_filt - sharpe_all
        total_diffs[i] = filt_pts.sum() - all_pts.sum()

    def _summ(x):
        ci_low, ci_high = np.percentile(x, [2.5, 97.5])
        p = min(1.0, 2 * min(float(np.mean(x <= 0)), float(np.mean(x >= 0))))
        return {"point_estimate": float(x.mean()), "ci_low": float(ci_low), "ci_high": float(ci_high), "p_value": p}

    return {"sharpe_diff": _summ(sharpe_diffs), "total_diff": _summ(total_diffs)}


def report(label: str, series: pd.Series, full_n: int):
    n = len(series)
    if n < 2:
        print(f"  {label}: too few trades (n={n})")
        return
    boot = block_bootstrap_mean(series.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    dd = max_drawdown(series.cumsum())
    print(f"  {label}: n={n} ({100*n/full_n:.1f}%)  mean={series.mean():+.3f}pt  p={boot.p_value:.4f}  "
          f"Sharpe={sharpe(series):+.4f}  total={series.sum():+.2f}pt  maxDD={dd:.2f}pt  "
          f"win_rate={100*(series>0).mean():.1f}%")


def opening_range_filter_test(strategy_trades: pd.DataFrame, opening_ranges: pd.Series, label: str,
                               dev_end: date, date_col: str, pts_col: str):
    print(f"\n{'='*90}\n(2) BINARY OPENING-RANGE FILTER -- {label}\n{'='*90}")
    trades = strategy_trades.copy()
    trades["opening_range"] = trades[date_col].map(lambda d: opening_ranges.get(d, np.nan))
    trades = trades.dropna(subset=["opening_range"]).reset_index(drop=True)
    full_n = len(trades)
    if full_n < 20:
        print(f"  Too few trades with matched opening_range (n={full_n}) -- skipping.")
        return

    dev_thresh = trades.loc[pd.to_datetime(trades[date_col]) <= pd.Timestamp(dev_end), "opening_range"].median()
    print(f"  Dev-block median opening range (the frozen split threshold): {dev_thresh:.2f}pt")

    low_mask = (trades["opening_range"] < dev_thresh).to_numpy()
    print("\n  -- Point estimates --")
    report("Baseline (all trades)", trades[pts_col], full_n)
    report("Low-opening-range days (TRADE)", trades.loc[low_mask, pts_col], full_n)
    report("High-opening-range days (SKIPPED under this filter)", trades.loc[~low_mask, pts_col], full_n)

    print("\n  -- Formal significance test (population-resample bootstrap) --")
    result = filter_bootstrap(trades[pts_col].to_numpy(), low_mask, n_bootstrap=5000, seed=0)
    sd, td = result["sharpe_diff"], result["total_diff"]
    print(f"    Sharpe(filtered) - Sharpe(baseline): {sd['point_estimate']:+.4f}  "
          f"95% CI=[{sd['ci_low']:+.4f},{sd['ci_high']:+.4f}]  p={sd['p_value']:.4f}  "
          f"significant: {sd['p_value'] < 0.05}")
    print(f"    Total(filtered) - Total(baseline):   {td['point_estimate']:+.2f}pt  "
          f"95% CI=[{td['ci_low']:+.2f},{td['ci_high']:+.2f}]  p={td['p_value']:.4f}  "
          f"significant: {td['p_value'] < 0.05}")


# ---------------------------------------------------------------------------
# (3) Time-of-day breakdown for opening_range (mirrors the VIX version)
# ---------------------------------------------------------------------------

WINDOWS = {
    "Rest of day (10:00-16:00, SSSSS's own baseline)": (time(10, 0), time(16, 0)),
    "Late morning (10:00-12:00)": (time(10, 0), time(12, 0)),
    "Midday (12:00-14:00)": (time(12, 0), time(14, 0)),
    "Afternoon (14:00-16:00)": (time(14, 0), time(16, 0)),
    "Last 30 min (15:30-16:00)": (time(15, 30), time(16, 0)),
}


def timeofday_analysis(rth: pd.DataFrame, opening_ranges: pd.Series):
    print(f"\n{'='*90}\n(3) TIME-OF-DAY: does opening_range predict SOME sub-windows better than others?\n{'='*90}")
    for label, (start, end) in WINDOWS.items():
        window_range = build_windowed_range(rth, start, end)
        window_range.index = pd.to_datetime(window_range.index)
        common = opening_ranges.index.intersection(window_range.index)
        common_dev = [d for d in common if d <= pd.Timestamp(DEV_END)]
        if len(common_dev) < 30:
            continue
        x = opening_ranges.loc[common_dev]
        y = window_range.loc[common_dev]
        r, p = stats.pearsonr(x, y)
        print(f"  {label}: n={len(common_dev)}  r={r:+.4f}  R²={r**2:.4f}  p={p:.2e}")


def _self_test():
    # Quartile-probability logic: a perfectly rank-correlated synthetic
    # series must show the top opening-range quartile always producing
    # the top rest-range quartile (P=100%), and the bottom quartile never.
    n = 400
    x = np.arange(n)
    df = pd.DataFrame({"date": pd.date_range("2020-01-01", periods=n, freq="B"),
                        "opening_range": x, "rest_range": x})
    dev = df.copy()
    q_rest_top = dev["rest_range"].quantile(0.75)
    dev["open_quartile"] = pd.qcut(dev["opening_range"], 4, labels=["Q1", "Q2", "Q3", "Q4"])
    p_top_in_q4 = (dev[dev["open_quartile"] == "Q4"]["rest_range"] >= q_rest_top).mean()
    assert p_top_in_q4 > 0.9, p_top_in_q4
    p_top_in_q1 = (dev[dev["open_quartile"] == "Q1"]["rest_range"] >= q_rest_top).mean()
    assert p_top_in_q1 < 0.1, p_top_in_q1
    print("Self-tests passed.")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute RTH bars 2020-2024...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))
    opening_panel = build_opening_panel(rth)
    opening_panel["date"] = pd.to_datetime(opening_panel["date"])
    opening_ranges = opening_panel.set_index("date")["opening_range"]

    bigmove_analysis(opening_panel)

    print("\nLoading Monday-RTH trades...")
    monday_trades = build_monday_trades()
    monday_trades["date"] = pd.to_datetime(monday_trades["date"])
    opening_range_filter_test(monday_trades, opening_ranges, "Monday-RTH", DEV_END, "date", "net_pts")

    print("\nLoading H_S trades...")
    hs_trades = build_hs_atr_trades()
    hs_trades["entry_date"] = pd.to_datetime(hs_trades["entry_date"])
    opening_range_filter_test(hs_trades, opening_ranges, "H_S", DEV_END, "entry_date", "net_pts")

    timeofday_analysis(rth, opening_ranges)


if __name__ == "__main__":
    main()
