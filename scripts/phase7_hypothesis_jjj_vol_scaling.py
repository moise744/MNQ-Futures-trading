"""Phase 7 -- Hypothesis JJJ vol-scaled position sizing diagnostic. Tests
whether inverse-realized-vol position sizing resolves the DSR tension,
mirroring the exact diagnostic already run for XAU/USD's H47 (which found
it does NOT help). NOT logged against the variant budget.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.variant_budget import load_all_trials

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VOL_WINDOW = 20
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"
NON_PNL_HORIZONS = {"fomc_pre_post_vol_diff", "nfp_pre_post_vol_diff", "cpi_pre_post_vol_diff",
                    "nvda_earnings_pre_post_vol_diff", "closing_premium_ratio_2023"}


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ dev block {DEV_START} -> {DEV_END}...")
    minute = load_continuous_front_month(start=DEV_START, end=DEV_END, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()
    daily["mnq_return"] = daily["close"].diff()
    daily["realized_vol"] = daily["mnq_return"].rolling(VOL_WINDOW).std().shift(1)  # causal

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    valid = merged.dropna(subset=["dollar_change", "mnq_return", "realized_vol"]).reset_index(drop=True)
    valid = valid[valid["realized_vol"] > 0].reset_index(drop=True)
    print(f"n={len(valid)}")

    trade_side = -np.sign(valid["dollar_change"])
    unscaled_return = (trade_side * valid["mnq_return"]).tolist()

    target_vol = valid["realized_vol"].mean()
    scale = target_vol / valid["realized_vol"]
    vol_scaled_return = (trade_side * valid["mnq_return"] * scale).tolist()

    unscaled_sharpe = sharpe_ratio(unscaled_return)
    scaled_sharpe = sharpe_ratio(vol_scaled_return)
    print(f"\nUnscaled Sharpe:   {unscaled_sharpe:+.5f}")
    print(f"Vol-scaled Sharpe: {scaled_sharpe:+.5f}")

    trials = load_all_trials()
    rows = []
    for t in trials:
        if t.return_series_horizon in NON_PNL_HORIZONS:
            continue
        if t.return_series and len(t.return_series) >= 3 and np.std(t.return_series) > 0:
            rows.append(t.return_series)
    trial_sharpes = [sharpe_ratio(s) for s in rows]

    print("\n" + "=" * 70)
    print("DSR CHECK -- unscaled vs vol-scaled, against the corrected MNQ benchmark")
    print("=" * 70)
    dsr_unscaled = deflated_sharpe_ratio(unscaled_return, trial_sharpes, n_trials=len(rows))
    dsr_scaled = deflated_sharpe_ratio(vol_scaled_return, trial_sharpes, n_trials=len(rows))
    print(f"  Unscaled:   Sharpe={dsr_unscaled.sharpe_ratio:+.5f}  DSR={dsr_unscaled.dsr:.6f}")
    print(f"  Vol-scaled: Sharpe={dsr_scaled.sharpe_ratio:+.5f}  DSR={dsr_scaled.dsr:.6f}")


if __name__ == "__main__":
    main()
