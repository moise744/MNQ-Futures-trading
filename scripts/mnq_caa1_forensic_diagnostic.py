"""MNQ_CAA1 -- Track A forensic diagnostic, owner-directed (2026-09-08):
diagnose the EXACT FROZEN, already-registered candidate (base
absorption-test population + the LOW-overnight-range filter) without
modifying it in any way. Reuses `find_absorption_tests_causal`,
`mnq_caa1_causal_vol_threshold`, `mnq_caa1_causal_orange_threshold`
from `engine/live_signals.py` verbatim -- the exact causally-verified
functions already confirmed to reproduce the registered candidate's own
statistical record (v22.227-228). NO threshold, stop, horizon, or filter
is changed anywhere in this script. Any regime/feature breakdown below
is DIAGNOSTIC ONLY -- explicitly not a new filter, not folded into
MNQ_CAA1's own specification.

Answers Track A questions 1-7, 9-10 for MNQ_CAA1 (Q8 is XAU-specific).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.live_signals import (
    find_absorption_tests_causal,
    mnq_caa1_causal_orange_threshold,
    mnq_caa1_causal_vol_threshold,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

HORIZON = 15
STOP_POINTS = 276.04
COST_POINTS = 1.5
POINT_VALUE = 2.0
CR_WINDOW_BARS = 30  # matches the already-validated clustering-ratio classifier (v22.1)


def build_full_dataset():
    print("Loading MNQ corpus and rebuilding the FROZEN event population (unchanged logic)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    daily_hi = rth.groupby("trade_date")["high"].max()
    daily_lo = rth.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi = {d: np.nan for d in dates_sorted}
    prior_lo = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_hi[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    rth["prior_day_high"] = rth["trade_date"].map(prior_hi)
    rth["prior_day_low"] = rth["trade_date"].map(prior_lo)

    vol_avg = rth["volume"].rolling(20 * 390, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    vol_thresh = mnq_caa1_causal_vol_threshold(rth["vol_ratio"])
    evaluated = find_absorption_tests_causal(rth, vol_thresh)

    # diagnostic-only clustering ratio (activity regime), NOT a filter
    roll_mean = rth["volume"].rolling(CR_WINDOW_BARS, min_periods=15).mean().shift(1)
    roll_var = rth["volume"].rolling(CR_WINDOW_BARS, min_periods=15).var().shift(1)
    rth["clustering_ratio"] = roll_var / roll_mean

    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(20).mean()
    daily_orange_ratio = orange["overnight_range"] / orange["orange_avg20"]
    orange_thresh = mnq_caa1_causal_orange_threshold(daily_orange_ratio)

    events = evaluated[evaluated["test_dir"] != 0].copy()
    events["clustering_ratio"] = events.index.map(rth["clustering_ratio"])
    events["trade_date_ts"] = pd.to_datetime(events["trade_date"])
    events["orange_ratio"] = events["trade_date_ts"].map(daily_orange_ratio)
    events["orange_cutoff"] = events["trade_date_ts"].map(orange_thresh)
    events["passes_filter"] = (
        events["orange_ratio"].notna() & events["orange_cutoff"].notna()
        & (events["orange_ratio"] <= events["orange_cutoff"])
    )

    # distance-to-level: how close (as a fraction of the allowed tolerance) the test bar came
    prior_range = events["prior_day_high"] - events["prior_day_low"]
    tol = prior_range * 0.10
    is_res = events["test_dir"] == 1
    dist_frac = np.where(
        is_res,
        (events["prior_day_high"] - events["high"]) / tol,
        (events["low"] - events["prior_day_low"]) / tol,
    )
    events["dist_to_level_frac"] = dist_frac  # 0 = touched the level exactly, 1 = at the tolerance edge

    events["hour"] = events.index.hour
    events["weekday"] = events.index.day_name()
    events["month_str"] = events["trade_date_ts"].dt.strftime("%Y-%m")
    events["year"] = events["trade_date_ts"].dt.strftime("%Y")

    # full forward path: MAE/MFE + time-to-MFE, and the exact registered P&L rule
    highs, lows, closes = rth["high"], rth["low"], rth["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth.index)}
    n = len(rth)
    rows = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        direction = row["test_dir"]
        entry_price = closes.iloc[pos]
        end_pos = min(pos + HORIZON, n - 1)
        highs_fwd = highs.iloc[pos + 1:end_pos + 1].to_numpy()
        lows_fwd = lows.iloc[pos + 1:end_pos + 1].to_numpy()
        closes_fwd = closes.iloc[pos + 1:end_pos + 1].to_numpy()
        if len(closes_fwd) == 0:
            continue
        if direction == 1:
            mfe_path = highs_fwd - entry_price
            mae_path = entry_price - lows_fwd
            close_pnl = closes_fwd - entry_price
        else:
            mfe_path = entry_price - lows_fwd
            mae_path = highs_fwd - entry_price
            close_pnl = entry_price - closes_fwd
        running_mae = np.maximum.accumulate(mae_path)
        hit = np.where(running_mae >= STOP_POINTS)[0]
        stopped_out = len(hit) > 0
        gross_pnl = -STOP_POINTS if stopped_out else close_pnl[min(HORIZON, len(close_pnl)) - 1]
        net_pnl_usd = (gross_pnl - COST_POINTS) * POINT_VALUE
        mfe = mfe_path.max()
        mae = mae_path.max()
        time_to_mfe = int(np.argmax(mfe_path)) + 1  # bars from entry

        rows.append({
            "entry_ts": ts, "trade_date": row["trade_date"], "direction": "LONG" if direction == 1 else "SHORT",
            "vol_ratio": row["vol_ratio"], "dist_to_level_frac": row["dist_to_level_frac"],
            "hour": row["hour"], "weekday": row["weekday"], "month": row["month_str"], "year": row["year"],
            "clustering_ratio": row["clustering_ratio"], "orange_ratio": row["orange_ratio"],
            "passes_filter": row["passes_filter"],
            "gross_pnl_pts": gross_pnl, "net_pnl_usd": net_pnl_usd, "stopped_out": stopped_out,
            "mfe_pts": mfe, "mae_pts": mae, "time_to_mfe_min": time_to_mfe,
        })
    return pd.DataFrame(rows)


def sanity_check(df: pd.DataFrame):
    filtered = df[df["passes_filter"]]
    print(f"\nSanity check against the already-published filtered simulation (v22.231):")
    print(f"  This script's own filtered total: n={len(filtered)}, net=${filtered['net_pnl_usd'].sum():,.2f}")
    print(f"  (Published: n=459, net=$5,636.00 -- should match closely; small differences possible if any")
    print(f"   NaN-window/edge-of-data bars are dropped slightly differently.)")


def top5_vs_rest(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 100}\n{label}: top-5%-of-trades vs. the rest\n{'=' * 100}")
    n_top = max(1, int(len(df) * 0.05))
    ranked = df.sort_values("net_pnl_usd", ascending=False)
    top = ranked.iloc[:n_top]
    rest = ranked.iloc[n_top:]
    print(f"  n_top={len(top)}, n_rest={len(rest)}")
    for col in ["vol_ratio", "dist_to_level_frac", "mfe_pts", "mae_pts", "time_to_mfe_min", "clustering_ratio"]:
        print(f"  {col:20s}: top mean={top[col].mean():10.3f}  rest mean={rest[col].mean():10.3f}")
    print(f"  direction split, top: {top['direction'].value_counts().to_dict()}")
    print(f"  direction split, rest: {(rest['direction'].value_counts(normalize=True)*100).round(1).to_dict()}")
    print(f"  weekday split, top: {top['weekday'].value_counts().to_dict()}")
    print(f"  hour split, top: {sorted(top['hour'].tolist())}")
    print(f"  year split, top: {top['year'].value_counts().to_dict()}")
    print(f"  MFE/MAE ratio, top: {(top['mfe_pts']/top['mae_pts'].replace(0,np.nan)).mean():.2f}   "
          f"rest: {(rest['mfe_pts']/rest['mae_pts'].replace(0,np.nan)).mean():.2f}")
    return top, rest


def concentration_curve(df: pd.DataFrame, label: str):
    print(f"\n{label}: cumulative P&L contribution by trade rank (best to worst)")
    ranked = df.sort_values("net_pnl_usd", ascending=False)["net_pnl_usd"]
    total = ranked.sum()
    cum = ranked.cumsum()
    for pct in [1, 5, 10, 20, 30, 50]:
        k = max(1, int(len(ranked) * pct / 100))
        print(f"  top {pct:>3}% ({k:>4} trades): cumulative ${cum.iloc[k-1]:>10,.2f} = {100*cum.iloc[k-1]/total:>6.1f}% of total")

    print(f"  Per-year: is concentration a broad, every-year phenomenon, or one-off?")
    for yr, grp in df.groupby("year"):
        n_top_yr = max(1, int(len(grp) * 0.05))
        top_yr_share = grp.sort_values("net_pnl_usd", ascending=False)["net_pnl_usd"].iloc[:n_top_yr].sum()
        yr_total = grp["net_pnl_usd"].sum()
        share = 100 * top_yr_share / yr_total if yr_total != 0 else float("nan")
        print(f"    {yr}: n={len(grp):>3}, total=${yr_total:>9,.2f}, top-5%-of-that-year's-own-share={share:>6.1f}%")


def regime_expectancy(df: pd.DataFrame, label: str):
    print(f"\n{label}: DIAGNOSTIC-ONLY expectancy by regime (not a proposed filter)")
    for col, bins in [("clustering_ratio", 3), ("vol_ratio", 3), ("dist_to_level_frac", 3)]:
        valid = df.dropna(subset=[col])
        try:
            q = pd.qcut(valid[col], bins, labels=[f"low", "mid", "high"], duplicates="drop")
        except ValueError:
            continue
        g = valid.groupby(q, observed=True)["net_pnl_usd"].agg(["count", "mean", "sum"])
        print(f"  by {col} tercile:\n{g.to_string()}")
    print(f"  by weekday:\n{df.groupby('weekday')['net_pnl_usd'].agg(['count','mean','sum']).to_string()}")
    print(f"  by hour:\n{df.groupby('hour')['net_pnl_usd'].agg(['count','mean','sum']).to_string()}")


def alt_sizing(df: pd.DataFrame, label: str):
    print(f"\n{label}: alternative sizing-convention ROI (diagnostic only -- primary convention unchanged)")
    total_pnl = df["net_pnl_usd"].sum()
    years = 6.0
    annual = total_pnl / years
    worst_trade = -df["net_pnl_usd"].min() * -1  # already negative; take abs below
    worst_trade_abs = abs(df["net_pnl_usd"].min())
    mae_usd = df["mae_pts"] * POINT_VALUE
    p95_mae = np.percentile(mae_usd, 95)
    p99_mae = np.percentile(mae_usd, 99)
    stop_dollar = STOP_POINTS * POINT_VALUE

    for basis_name, basis_value in [
        ("1% vs actual worst observed loss (PRIMARY, unchanged)", worst_trade_abs),
        ("1% vs 95th-percentile MAE (not the single worst trade)", p95_mae),
        ("1% vs 99th-percentile MAE", p99_mae),
        ("1% vs the fixed catastrophic-stop distance itself (worst POSSIBLE, not worst observed)", stop_dollar),
    ]:
        implied = basis_value / 0.01
        roi = annual / implied * 100
        print(f"  {basis_name}: risk basis=${basis_value:,.2f} -> implied account=${implied:,.0f} -> ROI={roi:.2f}%/yr")


def main():
    df = build_full_dataset()
    sanity_check(df)

    print(f"\nTotal events (all, unfiltered): {len(df):,}")
    print(f"Gross edge/trade (unfiltered): {df['gross_pnl_pts'].mean():.4f} pts = ${df['gross_pnl_pts'].mean()*POINT_VALUE:.2f}")

    filtered = df[df["passes_filter"]].copy()

    for label, data in [("UNFILTERED (all events)", df), ("FILTERED (LOW-overnight-range)", filtered)]:
        top5_vs_rest(data, label)
        concentration_curve(data, label)
        alt_sizing(data, label)

    regime_expectancy(df, "UNFILTERED (all events)")

    df.to_csv(Path(__file__).resolve().parent.parent / "reports" / "mnq_caa1_forensic_trade_features.csv", index=False)
    print("\nWrote: reports/mnq_caa1_forensic_trade_features.csv")


if __name__ == "__main__":
    main()
