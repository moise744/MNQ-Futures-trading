"""Stage 2 engineering (RESEARCH_RULES.md 0.14): VXN-conditioned position sizing
for the already-validated Monday-RTH strategy (`strategies/monday_rth_
effect_mnq/`).

NOT a new Stage 1 hypothesis -- Monday-RTH is already validated. This
reuses V3's own exact, unchanged entry/exit/stop logic (RESEARCH_RULES.md 0.11,
via monday_rth_vix_scaled_sizing_engineering.build_monday_trades) and asks
a single, isolated Stage 2 question: does scaling position size inversely
to VXN's own level (the SAME predictor already formally validated twice
this session -- Hypotheses AAAAAAA/opening-window and BBBBBBB/closing-
window -- for its ability to forecast intraday magnitude) improve
risk-adjusted performance, holding the entry/exit signal itself completely
fixed?

This is a genuinely different sizing signal from every one of the four
already-tried and failed sizing attempts on Monday-RTH/H_S (single VIX,
joint VIX+overnight-range, applied to both strategies) -- VXN has never
been used for sizing before. The regression here (VXN level -> Monday's
own full-day RTH range) is fit FRESH on dev-block data only, mirroring
Hypothesis XXXX's own established convention exactly -- NOT a reuse of
AAAAAAA's or BBBBBBB's own window-specific regressions, since Monday-RTH's
own exposure spans the FULL day, not a 30-minute window.

Budget-free (Stage 2 engineering on an already-validated mechanism does
not consume the MNQ variant budget).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from scripts.monday_rth_vix_scaled_sizing_engineering import (
    build_monday_trades, SAMPLE_START, SAMPLE_END, SIZE_MULT_FLOOR, SIZE_MULT_CEIL,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range

VXN_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "vxn_daily_full_history.csv"
DEV_END = date(2023, 12, 31)  # matches XXXX's/AAAAAAA's/BBBBBBB's own dev/validation boundary


def load_vxn() -> pd.DataFrame:
    df = pd.read_csv(VXN_PATH)
    df["date"] = pd.to_datetime(df["date"])
    return df.rename(columns={"close": "VXNCLS"})


def build_vxn_range_panel(vxn: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per trading day t: VXN close on day t (known at day t's own
    close), paired with day t+1's own FULL RTH range -- the next AVAILABLE
    trading day, correctly skipping weekends/holidays. Genuinely distinct
    from the disclosed-unconfirmable Discovery finding (both blocks peeked
    together): here, ONLY dev-block rows are used to fit the regression --
    the regression is applied out-of-sample to Monday's own trade dates,
    a legitimate Stage 2 engineering use, not a re-run of that Stage 1
    claim."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)
    rows = []
    for _, row in vxn.iterrows():
        d = row["date"]
        later = dr_dates[dr_dates > pd.Timestamp(d)]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({"date": d, "VXNCLS": row["VXNCLS"], "fwd_rth_range": float(dr.loc[next_day.date()])})
    return pd.DataFrame(rows)


def zscore(x: pd.Series, mean: float, std: float) -> pd.Series:
    return (x - mean) / std


def fit_vxn_range_model(vxn: pd.DataFrame, daily_range: pd.Series):
    """Fits VXN level -> forward RTH range on DEV-BLOCK data only (2020-
    2023), mirroring Hypothesis XXXX's own established fitting convention
    exactly. Not the same regression as AAAAAAA/BBBBBBB (which target a
    30-minute window specifically) -- this targets the FULL day, matching
    Monday-RTH's own actual holding period."""
    panel = build_vxn_range_panel(vxn, daily_range)
    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    mean, std = dev["VXNCLS"].mean(), dev["VXNCLS"].std()
    x_z = zscore(dev["VXNCLS"], mean, std)
    X = sm.add_constant(pd.DataFrame({"vxn_z": x_z}))
    model = sm.OLS(dev["fwd_rth_range"].to_numpy(), X).fit()
    return {"intercept": model.params["const"], "coef": model.params["vxn_z"], "mean": mean, "std": std,
            "r_squared": model.rsquared, "n_dev": len(dev)}


def prior_vxn_close(vxn: pd.DataFrame, monday: date) -> float | None:
    """The last available VXN close strictly BEFORE this Monday (i.e. the
    preceding Friday, or earlier if a holiday) -- causally clean."""
    prior = vxn[vxn["date"] < pd.Timestamp(monday)]
    if len(prior) == 0:
        return None
    return float(prior.iloc[-1]["VXNCLS"])


def _self_test():
    """Boundary-case verification: prior_vxn_close must strictly precede
    the given Monday (never same-day, never look ahead), and correctly
    skip over a gap."""
    synth_vxn = pd.DataFrame({
        "date": pd.to_datetime(["2023-01-02", "2023-01-03", "2023-01-06"]),
        "VXNCLS": [20.0, 21.0, 22.0],
    })
    assert prior_vxn_close(synth_vxn, date(2023, 1, 9)) == 22.0
    assert prior_vxn_close(synth_vxn, date(2023, 1, 6)) == 21.0  # not same-day
    print("Self-tests passed.")


def sharpe(x: pd.Series) -> float:
    return float(x.mean() / x.std()) if x.std() > 0 else float("nan")


def max_drawdown(equity: pd.Series) -> float:
    running_max = equity.cummax()
    dd = equity - running_max
    return float(dd.min())


def main():
    _self_test()

    print("Loading Monday-RTH trades (V3's own frozen entry/exit/stop logic, unchanged)...")
    trades = build_monday_trades()
    print(f"  {len(trades)} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    print("Loading VXN data...")
    vxn = load_vxn()
    vxn_bounded = vxn[(vxn["date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vxn["date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)

    print("Fitting VXN -> forward full-day RTH range regression (DEV BLOCK ONLY, a fresh fit, mirroring "
          "XXXX's own established convention)...")
    model = fit_vxn_range_model(vxn_bounded, daily_range)
    print(f"  intercept={model['intercept']:.4f}  coef={model['coef']:.4f}  R2={model['r_squared']:.4f}  "
          f"n_dev={model['n_dev']}")

    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()
    print(f"  Target range (dev-block mean actual RTH range, the sizing anchor): {target_range:.4f} pts")

    print("\nComputing VXN-based predicted range and size multiplier per Monday trade...")
    predicted_ranges, multipliers = [], []
    for d in trades["date"]:
        v = prior_vxn_close(vxn_bounded, d)
        if v is None:
            predicted_ranges.append(np.nan)
            multipliers.append(1.0)
            continue
        vz = (v - model["mean"]) / model["std"]
        pred = max(model["intercept"] + model["coef"] * vz, 1.0)
        mult = np.clip(target_range / pred, SIZE_MULT_FLOOR, SIZE_MULT_CEIL)
        predicted_ranges.append(pred)
        multipliers.append(mult)

    trades["predicted_range"] = predicted_ranges
    trades["size_multiplier"] = multipliers
    trades["scaled_net_pts"] = trades["net_pts"] * trades["size_multiplier"]

    print(f"  Size multiplier: mean={trades['size_multiplier'].mean():.3f}  "
          f"min={trades['size_multiplier'].min():.3f}  max={trades['size_multiplier'].max():.3f}  "
          f"std={trades['size_multiplier'].std():.3f}")

    print("\n" + "=" * 78)
    print("COMPARISON: ORIGINAL (constant 1x size) vs. VXN-SCALED sizing")
    print("=" * 78)
    orig = trades["net_pts"]
    scaled = trades["scaled_net_pts"]

    print(f"{'Metric':<38}{'Original':>18}{'VXN-scaled':>18}")
    print(f"{'Mean net pts/trade':<38}{orig.mean():>18.3f}{scaled.mean():>18.3f}")
    print(f"{'Std net pts/trade':<38}{orig.std():>18.3f}{scaled.std():>18.3f}")
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe(orig):>18.4f}{sharpe(scaled):>18.4f}")
    print(f"{'Total net pts':<38}{orig.sum():>18.2f}{scaled.sum():>18.2f}")
    orig_dd = max_drawdown(orig.cumsum())
    scaled_dd = max_drawdown(scaled.cumsum())
    print(f"{'Max drawdown (pts, equity curve)':<38}{orig_dd:>18.2f}{scaled_dd:>18.2f}")
    print(f"{'Win rate':<38}{(orig>0).mean()*100:>17.1f}%{(scaled>0).mean()*100:>17.1f}%")

    trades.to_csv("/tmp/monday_rth_vxn_sizing_trades.csv", index=False)


if __name__ == "__main__":
    main()
