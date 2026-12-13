"""XAUUSD_ARLB1 -- Track A forensic diagnostic, owner-directed
(2026-09-08): diagnose the EXACT FROZEN, already-registered candidate
(base Asian-range/London-breakout-fade population + the NARROW-Asian
-range filter) without modifying it in any way. Reuses `find_breakouts`,
`build_labeled` (already confirmed genuinely causal, v22.101) and
`xauusd_arlb1_causal_asian_threshold` from `engine/live_signals.py`
verbatim. NO threshold, stop, horizon, or filter is changed anywhere in
this script. Any regime/feature breakdown below is DIAGNOSTIC ONLY.

Answers Track A questions 1-10 for XAUUSD_ARLB1 (Q8, execution
fragility, is specifically covered here).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.live_signals import xauusd_arlb1_causal_asian_threshold
from engine.xauusd_corpus import load_range
from xauusd_arlb1_asian_range_conditioning_evidence_gathering import build_asian_range_ratio
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
STOP_POINTS = 21.63
POINT_VALUE = 10.0


def build_full_dataset():
    print("Loading XAU/USD corpus and rebuilding the FROZEN event population (unchanged logic)...")
    full = load_range("2020-01-01", "2026-12-31")
    labeled = build_labeled(full)
    asian_ratio = build_asian_range_ratio(labeled)
    asian_thresh = xauusd_arlb1_causal_asian_threshold(asian_ratio)

    events_all = find_breakouts(labeled)
    events = events_all[events_all["break_dir"] != 0].copy()
    events["utc_date_ts"] = pd.to_datetime(events["utc_date"])
    events["asian_ratio"] = events["utc_date_ts"].map(asian_ratio)
    events["asian_cutoff"] = events["utc_date_ts"].map(asian_thresh)
    events["passes_filter"] = (
        events["asian_ratio"].notna() & events["asian_cutoff"].notna()
        & (events["asian_ratio"] <= events["asian_cutoff"])
    )

    # distance-to-level: how far past the Asian hi/lo the breakout close came, in points
    is_up = events["break_dir"] == 1
    events["breakout_distance_pts"] = np.where(is_up, events["close"] - events["asian_hi"], events["asian_lo"] - events["close"])
    events["asian_range_pts"] = events["asian_hi"] - events["asian_lo"]

    events["hour_local"] = events.index.tz_convert("Europe/London").hour
    events["weekday"] = events.index.day_name()
    events["month_str"] = events["utc_date_ts"].dt.strftime("%Y-%m")
    events["year"] = events["utc_date_ts"].dt.strftime("%Y")

    london = labeled[labeled["session"] == "london"]
    highs, lows, closes, spread = london["high"], london["low"], london["close"], london["spread"]
    idx_pos = {ts: i for i, ts in enumerate(london.index)}
    n = len(london)
    rows = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        direction = -row["break_dir"]  # fade direction
        entry_price = closes.iloc[pos]
        entry_spread = spread.iloc[pos]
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
        net_pnl_pts = gross_pnl - entry_spread
        net_pnl_usd = net_pnl_pts * POINT_VALUE
        mfe = mfe_path.max()
        mae = mae_path.max()
        time_to_mfe = int(np.argmax(mfe_path)) + 1

        rows.append({
            "entry_ts": ts, "trade_date": row["utc_date"], "direction": "LONG" if direction == 1 else "SHORT",
            "breakout_distance_pts": row["breakout_distance_pts"], "asian_range_pts": row["asian_range_pts"],
            "hour_local": row["hour_local"], "weekday": row["weekday"], "month": row["month_str"], "year": row["year"],
            "asian_ratio": row["asian_ratio"], "passes_filter": row["passes_filter"], "entry_spread": entry_spread,
            "gross_pnl_pts": gross_pnl, "net_pnl_pts": net_pnl_pts, "net_pnl_usd": net_pnl_usd, "stopped_out": stopped_out,
            "mfe_pts": mfe, "mae_pts": mae, "time_to_mfe_min": time_to_mfe,
        })
    return pd.DataFrame(rows)


def sanity_check(df: pd.DataFrame):
    filtered = df[df["passes_filter"]]
    print(f"\nSanity check against the already-published filtered simulation (v22.231):")
    print(f"  This script's own filtered total: n={len(filtered)}, net=${filtered['net_pnl_usd'].sum():,.2f}")
    print(f"  (Published: n=861, net=$5,089.80)")


def top5_vs_rest(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 100}\n{label}: top-5%-of-trades vs. the rest\n{'=' * 100}")
    n_top = max(1, int(len(df) * 0.05))
    ranked = df.sort_values("net_pnl_usd", ascending=False)
    top = ranked.iloc[:n_top]
    rest = ranked.iloc[n_top:]
    print(f"  n_top={len(top)}, n_rest={len(rest)}")
    for col in ["breakout_distance_pts", "asian_range_pts", "mfe_pts", "mae_pts", "time_to_mfe_min", "entry_spread"]:
        print(f"  {col:22s}: top mean={top[col].mean():10.4f}  rest mean={rest[col].mean():10.4f}")
    print(f"  direction split, top: {top['direction'].value_counts().to_dict()}")
    print(f"  weekday split, top: {top['weekday'].value_counts().to_dict()}")
    print(f"  hour(London) split, top: {sorted(top['hour_local'].tolist())}")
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
    for col in ["asian_range_pts", "breakout_distance_pts"]:
        valid = df.dropna(subset=[col])
        try:
            q = pd.qcut(valid[col], 3, labels=["low", "mid", "high"], duplicates="drop")
        except ValueError:
            continue
        g = valid.groupby(q, observed=True)["net_pnl_usd"].agg(["count", "mean", "sum"])
        print(f"  by {col} tercile:\n{g.to_string()}")
    print(f"  by weekday:\n{df.groupby('weekday')['net_pnl_usd'].agg(['count','mean','sum']).to_string()}")
    print(f"  by hour (London local):\n{df.groupby('hour_local')['net_pnl_usd'].agg(['count','mean','sum']).to_string()}")


def alt_sizing(df: pd.DataFrame, label: str, years: float):
    print(f"\n{label}: alternative sizing-convention ROI (diagnostic only -- primary convention unchanged)")
    total_pnl = df["net_pnl_usd"].sum()
    annual = total_pnl / years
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


def edge_vs_spread_decomposition(df: pd.DataFrame):
    print(f"\nEdge magnitude vs. real spread, per trade (Q8: is the slippage fragility inherent?):")
    mean_gross = df["gross_pnl_pts"].mean()
    mean_spread = df["entry_spread"].mean()
    mean_net = df["net_pnl_pts"].mean()
    print(f"  Mean gross edge/trade: {mean_gross:.4f}pt (${mean_gross*10:.2f})")
    print(f"  Mean real spread charged/trade: {mean_spread:.4f}pt (${mean_spread*10:.2f})")
    print(f"  Mean net edge/trade: {mean_net:.4f}pt (${mean_net*10:.2f})")
    print(f"  Real spread already consumes {100*mean_spread/mean_gross:.1f}% of the gross edge before any added slippage")
    print(f"  Net edge is only {mean_net/mean_spread:.2f}x the size of the spread already being crossed --")
    print(f"  any additional cost of similar or larger magnitude than the spread itself will dominate the result.")


def main():
    df = build_full_dataset()
    sanity_check(df)

    print(f"\nTotal events (all, unfiltered): {len(df):,}")
    print(f"Gross edge/trade (unfiltered): {df['gross_pnl_pts'].mean():.4f} pts = ${df['gross_pnl_pts'].mean()*POINT_VALUE:.2f}")

    filtered = df[df["passes_filter"]].copy()
    years = (pd.to_datetime(df["trade_date"]).max() - pd.to_datetime(df["trade_date"]).min()).days / 365.25

    for label, data in [("UNFILTERED (all events)", df), ("FILTERED (NARROW-Asian-range)", filtered)]:
        top5_vs_rest(data, label)
        concentration_curve(data, label)
        alt_sizing(data, label, years)

    regime_expectancy(df, "UNFILTERED (all events)")
    edge_vs_spread_decomposition(filtered)

    df.to_csv(Path(__file__).resolve().parent.parent / "reports" / "xauusd_arlb1_forensic_trade_features.csv", index=False)
    print("\nWrote: reports/xauusd_arlb1_forensic_trade_features.csv")


if __name__ == "__main__":
    main()
