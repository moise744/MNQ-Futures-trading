"""VRP retested with the methodology fix identified by actually reading the
primary source (Bollerslev, Tauchen & Zhou 2009, full PDF, not a search
summary): the paper explicitly states its result "depend[s] crucially on...
accurate realized variation measures constructed from high-frequency
intraday, as opposed to daily, data." `vrp_evidence_gathering.py`'s first
pass used DAILY returns to build realized variance -- exactly the weaker
construction the paper itself warns against. This version builds realized
variance from the already-owned 1-minute MNQ data (5-minute squared returns
summed over the window), and adds the paper's own strongest-reported
horizon (quarterly, ~63 trading days) alongside the horizons already tested.

Not a fresh, unmotivated candidate -- a methodology correction on the
strongest candidate already found, directly traceable to reading the actual
paper rather than a search abstract. Same block-bootstrap discipline
throughout (learned from this session's own earlier naive-significance
mistake).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

VIX_PATH = "data/vix/vix_daily_2020_2023.csv"
TRADING_DAYS_PER_YEAR = 252
RV_WINDOW_DAYS = 21  # ~1 month, matching the paper's own base unit period
HORIZONS = {"5d": 5, "20d": 20, "60d": 60, "63d_quarterly": 63}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023) for HIGH-FREQUENCY "
          "realized variance -- the methodology fix...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close_1m = minute["close"]

    print("Resampling to 5-minute bars for realized variance (a standard, literature-typical "
          "high-frequency interval -- fine enough to be 'high-frequency' per the paper's own "
          "framing, coarse enough to avoid microstructure noise contaminating the variance estimate)...")
    close_5m = close_1m.resample("5min").last().dropna()
    log_ret_5m = np.log(close_5m).diff().dropna()
    log_ret_5m = log_ret_5m.to_frame("ret")
    log_ret_5m["date_only"] = log_ret_5m.index.date

    # Realized variance per calendar day: sum of squared 5-minute log returns that day,
    # annualized. This is the "model-free realized variance" construction the paper describes.
    daily_rv = log_ret_5m.groupby("date_only")["ret"].apply(lambda r: float((r ** 2).sum()))
    daily_rv = daily_rv.sort_index()
    print(f"  {len(daily_rv)} days with a high-frequency realized variance estimate")

    print(f"\nBuilding trailing {RV_WINDOW_DAYS}-day annualized realized variance from these "
          "daily high-frequency estimates (causal, no lookahead)...")
    rv_dates = daily_rv.index.to_numpy()
    rv_values = daily_rv.to_numpy()
    trailing_rv_annualized = np.full(len(rv_values), np.nan)
    for i in range(RV_WINDOW_DAYS, len(rv_values)):
        window = rv_values[i - RV_WINDOW_DAYS + 1 : i + 1]
        trailing_rv_annualized[i] = (TRADING_DAYS_PER_YEAR / RV_WINDOW_DAYS) * np.sum(window)
    rv_panel = pd.DataFrame({"date_only": rv_dates, "rv_var_hf": trailing_rv_annualized})

    print("\nBuilding MNQ daily closes and merging VIX...")
    daily_close = minute["close"].resample("1D").last().dropna()
    daily_close = daily_close.reset_index()
    daily_close.columns = ["ts", "close"]
    daily_close["date_only"] = daily_close["ts"].dt.date

    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["date"], utc=True).dt.date

    panel = daily_close.merge(vix[["date_only", "vix_close"]], on="date_only", how="inner")
    panel = panel.merge(rv_panel, on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days with close, VIX, and high-frequency RV all present")

    panel["iv_var"] = (panel["vix_close"] / 100.0) ** 2
    panel["vrp_hf"] = panel["iv_var"] - panel["rv_var_hf"]
    print(f"  VRP (high-freq RV): mean={panel['vrp_hf'].mean():+.5f}, "
          f"frac positive={float((panel['vrp_hf'] > 0).mean()):.1%}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    valid = panel.dropna(subset=["vrp_hf"]).copy()
    print(f"  {len(valid)} days with a valid high-freq VRP (post warm-up)")

    print("\n=== Check 1: does the PROPERLY-CONSTRUCTED (high-frequency RV) VRP predict forward "
          "MNQ returns? Block-bootstrap significance throughout. ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = valid.dropna(subset=[col])
        res = block_bootstrap_correlation(sub["vrp_hf"].tolist(), sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: regime breakdown by year, at the paper's own strongest-reported horizon "
          "(quarterly, 63 trading days) ===")
    valid["year"] = pd.to_datetime(valid["date_only"]).dt.year
    for yr in sorted(valid["year"].unique()):
        sub = valid[valid["year"] == yr].dropna(subset=["fwd_ret_63d_quarterly"])
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["vrp_hf"], sub["fwd_ret_63d_quarterly"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
