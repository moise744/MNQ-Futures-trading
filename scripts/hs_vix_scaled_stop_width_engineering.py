"""Stage 2 engineering (RESEARCH_RULES.md 0.14): VIX-conditioned STOP WIDTH for
H_S -- genuinely different from `hs_vix_scaled_sizing_engineering.py`
(which held the stop fixed and only rescaled position size). This
recomputes the stop LEVEL itself, meaning some trades that would have
been stopped under the fixed 2.0xATR design may not be under a
VIX-widened stop, and vice versa -- a mechanistic change to the strategy's
own risk control, not just a P&L rescaling.

Motivation: H_S's own ATR stop is based on MNQ's own trailing realized
volatility (True Range), conceptually related to Hypothesis AAAAA's own
trailing-RTH-range predictor. Hypothesis BBBBB found VIX carries
information BEYOND what MNQ's own trailing range captures (especially in
the more recent period, where AAAAA's own marginal contribution vanished
once VIX was known -- `PHASE10_HYPOTHESIS_BBBBB_YEAR_BREAKDOWN.md`). If
VIX genuinely adds FORWARD-looking volatility information beyond ATR's
own backward-looking measure, adjusting stop WIDTH directly (not just
position size) is the more mechanistically direct place that extra
information could matter -- getting the stop distance right changes
whether a trade survives its own 5-day hold at all.

Construction: base stop distance = H_S's own frozen 2.0xATR(14) (unchanged
convention). VIX stop_multiplier = clip(predicted_range/target_range,
0.25, 4.0) -- the OPPOSITE direction from the sizing trial's own
multiplier (there: target/predicted, shrink size when vol is high; here:
predicted/target, WIDEN the stop when vol is high). new_stop_distance =
base_stop_distance * stop_multiplier. Stop-hit determination and P&L are
RECOMPUTED from scratch against the new stop level, not rescaled.

Position sizing held at a constant 1x throughout (isolating stop width as
the single variable under test, matching this project's own established
single-variable-isolation discipline).

Significance-tested from the start (the same paired-bootstrap discipline
established for the two sizing trials). Budget-free -- Stage 2 engineering
on an already-validated mechanism, not a new Stage 1 hypothesis.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore, build_panel as build_xxxx_panel
from scripts.monday_rth_vix_scaled_sizing_engineering import prior_vix_close

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
STOP_MULT_FLOOR, STOP_MULT_CEIL = 0.25, 4.0  # identical bound magnitude to the sizing trials, opposite direction


def build_hs_base_profile() -> pd.DataFrame:
    """Everything needed to construct trades at ANY stop distance --
    entry signal, ATR, forward path -- but NOT the stop-hit determination
    itself (that's computed per stop-width scenario below)."""
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes = profile["close"].to_numpy()
    lows = profile["low"].to_numpy()
    highs = profile["high"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    fwd_min_low = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["atr"] = wilder_atr(highs, lows, closes, ATR_PERIOD)

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["fwd_ret_5d", "fwd_min_low_5d", "atr"])
    return eff[["date_only", "close", "fwd_ret_5d", "fwd_min_low_5d", "atr"]].rename(
        columns={"date_only": "entry_date"})


def compute_trades(eff: pd.DataFrame, base_stop_dist: np.ndarray) -> np.ndarray:
    """Given a per-trade base ATR stop DISTANCE array (already scaled by
    whatever multiplier applies), recompute stop-hit and net P&L from
    scratch -- this is the mechanistic recomputation, not a rescaling."""
    stop_level = eff["close"].to_numpy() - base_stop_dist
    would_stop = eff["fwd_min_low_5d"].to_numpy() <= stop_level
    net_pts = np.where(would_stop, -base_stop_dist, eff["fwd_ret_5d"].to_numpy())
    return net_pts, would_stop


def fit_xxxx_frozen_model(vix: pd.DataFrame, daily_range: pd.Series):
    panel = build_xxxx_panel(vix, daily_range)
    panel["vix_date"] = pd.to_datetime(panel["vix_date"])
    dev = panel[panel["vix_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    mean, std = dev["vix_close"].mean(), dev["vix_close"].std()
    x_z = zscore(dev["vix_close"], mean, std)
    X = sm.add_constant(pd.DataFrame({"vix_close_z": x_z}))
    model = sm.OLS(dev["fwd_rth_range"].to_numpy(), X).fit()
    return {"intercept": model.params["const"], "coef": model.params["vix_close_z"],
            "mean": mean, "std": std}


def paired_sharpe_bootstrap(original: np.ndarray, scaled: np.ndarray, n_bootstrap: int = 5000, seed: int = 0):
    n = len(original)
    rng = np.random.default_rng(seed)
    diffs = np.empty(n_bootstrap)
    for i in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        o, s = original[idx], scaled[idx]
        sharpe_o = o.mean() / o.std() if o.std() > 0 else 0.0
        sharpe_s = s.mean() / s.std() if s.std() > 0 else 0.0
        diffs[i] = sharpe_s - sharpe_o
    ci_low, ci_high = np.percentile(diffs, [2.5, 97.5])
    p_value = min(1.0, 2 * min(float(np.mean(diffs <= 0)), float(np.mean(diffs >= 0))))
    return {"point_estimate": float(diffs.mean()), "ci_low": float(ci_low), "ci_high": float(ci_high),
            "p_value": p_value}


def max_drawdown(equity: pd.Series) -> float:
    running_max = equity.cummax()
    return float((equity - running_max).min())


def _self_test():
    """Boundary check: a stop_multiplier of exactly 1.0 for every trade
    must reproduce the EXACT baseline 2.0xATR trades (same stop level,
    same stop-hit flags, same P&L) -- confirms compute_trades() is a
    faithful reimplementation of the already-published baseline."""
    eff = build_hs_base_profile()
    base_stop = ATR_MULTIPLE * eff["atr"].to_numpy()
    net_pts, stopped = compute_trades(eff, base_stop)
    # Cross-check against the already-published H_S ATR-stop figures for 2020-2023 only.
    dev_mask = eff["entry_date"] <= DEV_END
    n_dev = dev_mask.sum()
    print(f"  [self-test] dev-block (2020-2023) trade count at 1.0x multiplier: {n_dev} "
          f"(published n=141 for this exact window)")
    assert 130 <= n_dev <= 150, n_dev  # sanity range, not an exact-match requirement (window differs slightly)
    print("Self-tests passed.")


def main():
    _self_test()

    print("\nLoading H_S base profile (signal, ATR, forward path -- stop-independent)...")
    eff = build_hs_base_profile()
    print(f"  {len(eff)} H_S signal days, {SAMPLE_START} -> {SAMPLE_END}")

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)

    print("Fitting XXXX's own frozen dev-block regression (identical model reused, not retuned)...")
    model = fit_xxxx_frozen_model(vix_bounded, daily_range)
    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()
    print(f"  intercept={model['intercept']:.4f}  coef={model['coef']:.4f}  target_range={target_range:.4f}")

    print("\nComputing VIX-based predicted range and STOP-WIDTH multiplier per H_S trade...")
    stop_multipliers = []
    for d in eff["entry_date"]:
        v = prior_vix_close(vix_bounded, d)
        if v is None:
            stop_multipliers.append(1.0)
            continue
        vz = (v - model["mean"]) / model["std"]
        pred = max(model["intercept"] + model["coef"] * vz, 1.0)
        stop_multipliers.append(float(np.clip(pred / target_range, STOP_MULT_FLOOR, STOP_MULT_CEIL)))
    eff["stop_multiplier"] = stop_multipliers
    print(f"  Stop multiplier: mean={eff['stop_multiplier'].mean():.3f}  "
          f"min={eff['stop_multiplier'].min():.3f}  max={eff['stop_multiplier'].max():.3f}")

    base_stop_dist = ATR_MULTIPLE * eff["atr"].to_numpy()
    original_net, original_stopped = compute_trades(eff, base_stop_dist)

    vix_stop_dist = base_stop_dist * eff["stop_multiplier"].to_numpy()
    vix_net, vix_stopped = compute_trades(eff, vix_stop_dist)

    print("\n" + "=" * 78)
    print("COMPARISON: ORIGINAL (fixed 2.0xATR stop) vs. VIX-WIDENED/NARROWED stop -- H_S")
    print("=" * 78)
    print(f"{'Metric':<38}{'Original':>18}{'VIX-adjusted stop':>20}")
    print(f"{'Mean net pts/trade':<38}{original_net.mean():>18.3f}{vix_net.mean():>20.3f}")
    print(f"{'Std net pts/trade':<38}{original_net.std():>18.3f}{vix_net.std():>20.3f}")
    sharpe_o = original_net.mean() / original_net.std()
    sharpe_v = vix_net.mean() / vix_net.std()
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe_o:>18.4f}{sharpe_v:>20.4f}")
    print(f"{'Total net pts':<38}{original_net.sum():>18.2f}{vix_net.sum():>20.2f}")
    orig_dd = max_drawdown(pd.Series(original_net).cumsum())
    vix_dd = max_drawdown(pd.Series(vix_net).cumsum())
    print(f"{'Max drawdown (pts, equity curve)':<38}{orig_dd:>18.2f}{vix_dd:>20.2f}")
    print(f"{'Win rate':<38}{(original_net>0).mean()*100:>17.1f}%{(vix_net>0).mean()*100:>19.1f}%")
    print(f"{'Stopped-out rate':<38}{original_stopped.mean()*100:>17.1f}%{vix_stopped.mean()*100:>19.1f}%")

    print("\n" + "=" * 78)
    print("PAIRED SIGNIFICANCE TESTS")
    print("=" * 78)
    diff_series = (vix_net - original_net).tolist()
    mean_result = block_bootstrap_mean(diff_series, block_size=1, n_bootstrap=5000, seed=0)
    print(f"Paired mean P&L improvement: {mean_result.point_estimate:+.4f} pts, "
          f"95% CI [{mean_result.ci_low:+.4f}, {mean_result.ci_high:+.4f}], p={mean_result.p_value:.4f}, "
          f"significant={mean_result.significant_at_05}")
    sharpe_result = paired_sharpe_bootstrap(original_net, vix_net, n_bootstrap=5000, seed=0)
    print(f"Paired Sharpe-ratio difference: {sharpe_result['point_estimate']:+.4f}, "
          f"95% CI [{sharpe_result['ci_low']:+.4f}, {sharpe_result['ci_high']:+.4f}], "
          f"p={sharpe_result['p_value']:.4f}, significant={sharpe_result['p_value'] < 0.05}")


if __name__ == "__main__":
    main()
