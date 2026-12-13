"""Stage 2 characterization (RESEARCH_RULES.md 0.14, budget-free): does the
rolling-baseline joint model's own predicted elevated rest-of-day range
(Hypothesis TTTTT) correspond to genuinely TRENDING days (a large net
directional move, capturable by a breakout/momentum construction) or
merely CHOPPIER days (a large range built from back-and-forth movement
with little net progress, not directly monetizable by a simple
directional entry)?

This is the critical question before assuming TTTTT's own volatility
forecast can be turned into a profitable strategy: a volatility forecast
alone says nothing about direction, and "more range" is not automatically
"more tradeable" if it comes from noise rather than trend.

Metric: the "efficiency ratio" (net directional move / total range) for
the rest-of-day window, following the same net-displacement-over-total-
range logic already used elsewhere in this project (the closed
efficiency-ratio-reversion family, OOOO/PPPP) but applied here as a
CHARACTERIZATION tool, not a new trading signal.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.intraday_early_range_persistence_evidence_gathering import OPENING_END, build_panel as build_opening_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import (
    DEV_END, ROLLING_WINDOW, VALID_START, VALID_END, causal_rolling_ratio,
)
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH

RTH_END = time(16, 0)


def build_rest_of_day_efficiency(rth: pd.DataFrame) -> pd.DataFrame:
    """For each trading day: rest-of-day RANGE (already known, SSSSS's own
    construction) and rest-of-day NET MOVE (|close[16:00] - open[10:00]|,
    the net directional progress made during that same window) --
    efficiency = net_move / range, in [0, 1]: 1.0 = pure trend (price only
    ever moved in one direction), close to 0 = pure chop (large range,
    little net progress)."""
    rest = rth[rth["ny_time"] >= OPENING_END]
    rows = []
    for d, day_bars in rest.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        if len(day_bars) < 60:
            continue
        rng = day_bars["high"].max() - day_bars["low"].min()
        net_move = abs(day_bars["close"].iloc[-1] - day_bars["open"].iloc[0])
        efficiency = net_move / rng if rng > 0 else np.nan
        rows.append({"date": d, "rest_range": rng, "rest_net_move": net_move, "efficiency": efficiency})
    return pd.DataFrame(rows).dropna(subset=["efficiency"])


def _self_test():
    # A pure-trend synthetic day (monotonically rising, >=60 bars to clear
    # the real function's own minimum-bar guard) must show efficiency
    # close to 1.0; a pure round-trip chop day (ends where it started,
    # after ranging) must show efficiency close to 0.0.
    n = 100
    idx = pd.to_datetime(["2023-01-02"] * n)
    times = [time(10 + i // 60, i % 60) for i in range(n)]
    prices = np.linspace(100.0, 108.0, n)
    trend_day = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * n,
        "ny_time": times,
        "high": prices + 0.5,
        "low": prices - 0.5,
        "close": prices,
        "open": prices,
    }, index=idx)
    eff_trend = build_rest_of_day_efficiency(trend_day)
    assert eff_trend.iloc[0]["efficiency"] > 0.85, eff_trend.iloc[0]["efficiency"]

    # A round-trip chop day: oscillates widely but ends near where it started.
    chop_prices = 100.0 + 8.0 * np.sin(np.linspace(0, 6 * np.pi, n))
    chop_day = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * n,
        "ny_time": times,
        "high": chop_prices + 0.2,
        "low": chop_prices - 0.2,
        "close": chop_prices,
        "open": chop_prices,
    }, index=idx)
    eff_chop = build_rest_of_day_efficiency(chop_day)
    assert eff_chop.iloc[0]["efficiency"] < 0.15, eff_chop.iloc[0]["efficiency"]

    print("Self-tests passed.")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute RTH bars 2020-2024...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))

    print("Building rest-of-day efficiency panel (net_move / range)...")
    eff_panel = build_rest_of_day_efficiency(rth)
    eff_panel["date"] = pd.to_datetime(eff_panel["date"])

    print("Building TTTTT's own rolling-baseline-normalized predictors...")
    opening_panel = build_opening_panel(rth)
    opening_panel["date"] = pd.to_datetime(opening_panel["date"])
    opening_panel = opening_panel.sort_values("date").reset_index(drop=True)

    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix.rename(columns={"observation_date": "date", "VIXCLS": "vix_close"})
    merged = pd.merge(opening_panel, vix[["date", "vix_close"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["opening_range_ratio"] = causal_rolling_ratio(merged["opening_range"], ROLLING_WINDOW)
    merged["vix_ratio"] = causal_rolling_ratio(merged["vix_close"], ROLLING_WINDOW)
    merged = merged.dropna(subset=["opening_range_ratio", "vix_ratio"])

    panel = pd.merge(eff_panel, merged[["date", "opening_range_ratio", "vix_ratio"]], on="date", how="inner")
    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid = panel[(panel["date"] >= pd.Timestamp(VALID_START)) & (panel["date"] <= pd.Timestamp(VALID_END))].reset_index(drop=True)

    for label, df in [("DEV BLOCK (2020-2023)", dev), ("VALIDATION BLOCK (2024)", valid)]:
        print(f"\n{'='*90}\n{label}\n{'='*90}")
        print(f"  n = {len(df)}")
        print(f"  Overall mean efficiency: {df['efficiency'].mean():.4f}  (0=pure chop, 1=pure trend)")

        # Predicted-range proxy: opening_range_ratio + vix_ratio (a simple sum, matching TTTTT's own
        # positively-signed predictors, used here purely as a ranking variable for quartile-split analysis).
        df = df.assign(predicted_proxy=df["opening_range_ratio"] + df["vix_ratio"])
        df = df.assign(pred_quartile=pd.qcut(df["predicted_proxy"], 4, labels=["Q1 (low pred vol)", "Q2", "Q3", "Q4 (high pred vol)"]))
        for q in ["Q1 (low pred vol)", "Q2", "Q3", "Q4 (high pred vol)"]:
            sub = df[df["pred_quartile"] == q]
            print(f"    {q}: n={len(sub)}  mean efficiency={sub['efficiency'].mean():.4f}  "
                  f"mean range={sub['rest_range'].mean():.2f}pt  mean net_move={sub['rest_net_move'].mean():.2f}pt")

        r, p = stats.pearsonr(df["predicted_proxy"], df["efficiency"])
        print(f"  Correlation(predicted_proxy, efficiency): r={r:+.4f}  p={p:.4f}")


if __name__ == "__main__":
    main()
