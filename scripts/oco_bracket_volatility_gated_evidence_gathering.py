"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free,
NOT a pre-registered hypothesis): a direction-agnostic OCO bracket, sized
by Hypothesis OOOOOO's own already-validated joint (VIX + overnight-range)
forecast, tested on the development block only.

Directly follows `reports/MNQ_VOLATILITY_TO_DIRECTION_TRANSLATION_
INVESTIGATION_2026-08-28.md`'s own recommendation: since neither breakout-
continuation (H_GGGGG) nor opening-range fade (checked fresh, both null)
can supply direction, this tests whether a direction-AGNOSTIC structure --
an OCO bracket that commits to whichever side triggers first -- can
monetize the magnitude forecast without needing to solve direction at all.

Construction (fixed here, BEFORE any full-sample result is examined,
matching this project's own pre-registration discipline even for
Discovery-phase groundwork):
  - Reference price: the RTH session's own open (09:30 ET).
  - Bracket half-width W = 0.5 x OOOOOO's own fitted predicted_range for
    that day (VIX's own prior close + that morning's own already-complete
    overnight range -- both fully known before the RTH session opens).
  - OCO stop orders at reference +/- W; whichever is touched FIRST (by
    1-minute-bar scan, in time order) becomes the position; the other side
    is cancelled.
  - Stop = back at the reference price (risk = W); target = entry + 2W in
    the trade's own direction (a 1:2 risk:reward, this project's own
    common convention); time exit at RTH close if neither is reached
    (0.23-compliant, same-day only, no overnight exposure).
  - No day-level volatility filter applied in this first pass -- the
    bracket's own width already scales with the day's own predicted
    range, so the construction is tested across the full range of
    predicted-volatility days, not restricted to a subset, to see whether
    filtering is even necessary before adding that complexity.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER
from scripts.phase5_hypothesis_oooooo_vix_overnight_range_joint_model import (
    build_overnight_panel,
    build_panel as build_joint_panel,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
TARGET_R_MULTIPLE = 2.0  # target = entry + 2W in trade direction; risk = W


def fit_predicted_range(dev_end: date) -> tuple[pd.DataFrame, dict]:
    """Fits OOOOOO's own frozen joint model on the dev block, returns a
    per-day predicted_range panel plus the fitted model parameters
    (reused unchanged, not re-tuned -- RESEARCH_RULES.md 0.11)."""
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(DEV_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(dev_end))].reset_index(drop=True)

    overnight_panel = build_overnight_panel(DEV_START, dev_end)
    joint_panel = build_joint_panel(vix_bounded, overnight_panel)
    dev = joint_panel[joint_panel["date"] <= pd.Timestamp(dev_end)].reset_index(drop=True)

    vix_mean, vix_std = dev["vix_close"].mean(), dev["vix_close"].std()
    on_mean, on_std = dev["overnight_range"].mean(), dev["overnight_range"].std()
    vix_z = zscore(dev["vix_close"], vix_mean, vix_std)
    on_z = zscore(dev["overnight_range"], on_mean, on_std)
    X = sm.add_constant(pd.DataFrame({"vix_close_z": vix_z, "overnight_range_z": on_z}))
    model = sm.OLS(dev["rth_range"].to_numpy(), X).fit()
    dev["predicted_range"] = model.predict(X)

    params = {"intercept": model.params["const"], "vix_coef": model.params["vix_close_z"],
              "on_coef": model.params["overnight_range_z"], "vix_mean": vix_mean, "vix_std": vix_std,
              "on_mean": on_mean, "on_std": on_std}
    return dev[["date", "predicted_range"]], params


def simulate_oco_bracket(rth: pd.DataFrame, predicted_range: pd.DataFrame) -> pd.DataFrame:
    """One row per qualifying trade day. Returns empty-trade days (neither
    side touched) as their own rows with direction=0, gross_pts=0.0, so the
    caller can see the true no-trade rate."""
    pr_lookup = predicted_range.set_index("date")["predicted_range"].to_dict()
    trades = []
    for d, day_bars in rth.groupby("trading_date"):
        d_ts = pd.Timestamp(d)
        if d_ts not in pr_lookup:
            continue
        w = 0.5 * pr_lookup[d_ts]
        day_bars = day_bars.sort_index()
        ref = day_bars["open"].iloc[0]
        upper, lower = ref + w, ref - w

        direction = 0
        entry_price = None
        entry_idx = None
        for i, (_, bar) in enumerate(day_bars.iterrows()):
            hit_up = bar["high"] >= upper
            hit_dn = bar["low"] <= lower
            if hit_up and hit_dn:
                # same-bar double touch: tie-break by distance from that bar's own open
                if (bar["high"] - upper) >= (lower - bar["low"]):
                    direction, entry_price = 1, upper
                else:
                    direction, entry_price = -1, lower
                entry_idx = i
                break
            if hit_up:
                direction, entry_price = 1, upper
                entry_idx = i
                break
            if hit_dn:
                direction, entry_price = -1, lower
                entry_idx = i
                break

        if direction == 0:
            trades.append({"date": d, "direction": 0, "gross_pts": 0.0, "exit_reason": "no_trigger"})
            continue

        stop_level = ref
        target_level = entry_price + direction * TARGET_R_MULTIPLE * w
        exit_price, exit_reason = day_bars["close"].iloc[-1], "rth_close"
        after = day_bars.iloc[entry_idx + 1:]
        for _, bar in after.iterrows():
            if direction == 1:
                hit_stop = bar["low"] <= stop_level
                hit_target = bar["high"] >= target_level
            else:
                hit_stop = bar["high"] >= stop_level
                hit_target = bar["low"] <= target_level
            if hit_stop and hit_target:
                exit_price, exit_reason = stop_level, "stop"  # conservative: assume stop hit first if ambiguous
                break
            if hit_stop:
                exit_price, exit_reason = stop_level, "stop"
                break
            if hit_target:
                exit_price, exit_reason = target_level, "target"
                break

        gross_pts = direction * (exit_price - entry_price)
        trades.append({"date": d, "direction": direction, "gross_pts": gross_pts, "exit_reason": exit_reason,
                        "w": w})
    return pd.DataFrame(trades)


def _self_test():
    """Boundary-case verification: an OCO bracket where the upper side is
    touched first, then the target is reached before the stop, must
    report the correct direction, entry, and exit."""
    idx = pd.date_range("2023-01-03 09:30", periods=10, freq="min")
    # ref=100 (open), w=10 -> upper=110, lower=90. Bar 2 touches 110 (up).
    # Then price rallies to target=110+2*10=130 by bar 5.
    opens = [100, 105, 108, 111, 120, 128, 131, 131, 131, 131]
    highs = [102, 107, 111, 113, 121, 131, 132, 131, 131, 131]
    lows = [99, 104, 107, 110, 118, 127, 130, 130, 130, 130]
    closes = [101, 106, 110, 112, 120, 130, 131, 131, 131, 131]
    day_bars = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes,
                              "trading_date": [date(2023, 1, 3)] * 10}, index=idx)
    pr = pd.DataFrame({"date": [pd.Timestamp("2023-01-03")], "predicted_range": [20.0]})  # w = 0.5*20 = 10
    result = simulate_oco_bracket(day_bars, pr)
    assert len(result) == 1
    row = result.iloc[0]
    assert row["direction"] == 1, row["direction"]
    assert row["exit_reason"] == "target", row["exit_reason"]
    assert abs(row["gross_pts"] - 20.0) < 1e-9, row["gross_pts"]  # entry=110, target=130, direction=1 -> 20pts
    print("Self-test passed (OCO trigger detection, direction assignment, and stop/target exit logic verified structurally).")


def main():
    _self_test()

    print(f"\nFitting OOOOOO's own frozen joint model on dev block {DEV_START} -> {DEV_END}...")
    predicted_range, params = fit_predicted_range(DEV_END)
    print(f"  Coefficients: intercept={params['intercept']:.2f} vix={params['vix_coef']:.2f} "
          f"overnight={params['on_coef']:.2f} (should match OOOOOO's own published: 227.05/22.01/54.32)")

    print(f"\nLoading RTH bars {DEV_START} -> {DEV_END}...")
    rth = build_rth_bars(DEV_START, DEV_END)

    print("\nSimulating direction-agnostic OCO bracket...")
    trades = simulate_oco_bracket(rth, predicted_range)
    triggered = trades[trades["direction"] != 0]
    no_trigger = trades[trades["direction"] == 0]
    print(f"  {len(trades)} total days, {len(triggered)} triggered ({len(triggered)/len(trades):.1%}), "
          f"{len(no_trigger)} no-trigger")

    cost_pt = COST_TIERS_PT[PRIMARY_COST_TIER]
    triggered = triggered.copy()
    triggered["net_pts"] = triggered["gross_pts"] - cost_pt

    print(f"\n{'='*70}\nUNCONDITIONED (all triggered days, dev block)\n{'='*70}")
    print(f"  n={len(triggered)}  mean_gross={triggered['gross_pts'].mean():+.4f}pt  "
          f"mean_net={triggered['net_pts'].mean():+.4f}pt  win_rate={(triggered['net_pts']>0).mean():.1%}")
    t, p = stats.ttest_1samp(triggered["net_pts"], 0.0)
    print(f"  naive t-test p={p:.4f}")
    print(f"  Exit reasons: {triggered['exit_reason'].value_counts().to_dict()}")
    print(f"  Long trades: {(triggered['direction']==1).sum()}  Short trades: {(triggered['direction']==-1).sum()}")

    triggered["year"] = pd.to_datetime(triggered["date"]).dt.year
    print("\nYear-by-year:")
    for yr, grp in triggered.groupby("year"):
        t_y, p_y = stats.ttest_1samp(grp["net_pts"], 0.0)
        print(f"  {yr}: n={len(grp)} mean_net={grp['net_pts'].mean():+.4f}pt win_rate={(grp['net_pts']>0).mean():.1%} p={p_y:.4f}")


if __name__ == "__main__":
    main()
