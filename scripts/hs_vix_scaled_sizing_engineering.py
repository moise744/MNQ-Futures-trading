"""Stage 2 engineering (RESEARCH_RULES.md 0.14): VIX-conditioned position sizing
for the already-validated H_S strategy (ATR-stop variant,
`strategies/H_S_value_area_breakdown_reversion/`), mirroring the identical
methodology just applied to Monday-RTH
(`monday_rth_vix_scaled_sizing_engineering.py` /
`monday_rth_vix_sizing_significance_test.py`).

NOT a new Stage 1 hypothesis -- H_S is already validated (raw edge:
marginal but material, corrected p=0.0560; assembled strategy: ATR-stop
variant is the sole viable design). Reuses H_S's own exact, unchanged,
already-corrected (n=141-class) entry/exit/stop construction
(`hs_corrected_tradelevel_stats.py`, RESEARCH_RULES.md 0.11) and Hypothesis
XXXX's own already-fitted, frozen VIX regression (the IDENTICAL model
used for Monday-RTH, not refit or retuned for this new application, for
genuine cross-strategy comparability).

Genuinely different application from Monday-RTH's own case: H_S's stop
IS meaningfully binding (16.0% of trades stopped, per
`hs_corrected_tradelevel_stats.py`'s own printed comparison) -- so this
is a real test of whether VIX-conditioned sizing helps a strategy whose
risk is actually shaped by its own stop, not a sizing-only case like
Monday-RTH.

Includes the paired significance test from the start (Monday-RTH's own
point-estimate-first, significance-test-second sequence already showed
why: report both together, honestly, this time.

Budget-free -- Stage 2 engineering on an already-validated mechanism.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore, build_panel as build_xxxx_panel
from scripts.monday_rth_vix_scaled_sizing_engineering import prior_vix_close  # reused verbatim (RESEARCH_RULES.md 0.11)

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)  # matches XXXX's own dev/validation boundary, for coefficient-fitting only
SIZE_MULT_FLOOR, SIZE_MULT_CEIL = 0.25, 4.0  # identical safeguard to the Monday-RTH trial, not re-tuned


def build_hs_atr_trades() -> pd.DataFrame:
    """Reused verbatim from hs_corrected_tradelevel_stats.py's own ATR-stop
    trade construction, extended only in date range (2020-2024 instead of
    2020-2023) to match VIX data availability and the Monday-RTH
    comparison window -- entry/exit/stop LOGIC completely unchanged."""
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

    eff["stop_atr"] = eff["close"] - ATR_MULTIPLE * eff["atr"]
    stop_level = eff["stop_atr"].to_numpy()
    stop_dist = eff["close"].to_numpy() - stop_level
    would_stop = eff["fwd_min_low_5d"].to_numpy() <= stop_level
    eff["net_pts"] = np.where(would_stop, -stop_dist, eff["fwd_ret_5d"].to_numpy())
    eff["stopped"] = would_stop
    return eff[["date_only", "net_pts", "stopped"]].rename(columns={"date_only": "entry_date"})


def fit_xxxx_frozen_model(vix: pd.DataFrame, daily_range: pd.Series):
    """Identical to the Monday-RTH engineering script's own model-fitting
    (RESEARCH_RULES.md 0.11 reuse, not re-derived)."""
    panel = build_xxxx_panel(vix, daily_range)
    panel["vix_date"] = pd.to_datetime(panel["vix_date"])
    dev = panel[panel["vix_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    mean, std = dev["vix_close"].mean(), dev["vix_close"].std()
    x_z = zscore(dev["vix_close"], mean, std)
    import statsmodels.api as sm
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
    """Boundary check: an identical scaled/original pair must show zero
    paired difference (mirrors the Monday-RTH script's own self-test)."""
    rng = np.random.default_rng(1)
    x = rng.normal(5, 20, size=50)
    result = paired_sharpe_bootstrap(x, x.copy(), n_bootstrap=200, seed=1)
    assert abs(result["point_estimate"]) < 1e-9
    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading H_S ATR-stop trades (corrected construction, unchanged entry/exit/stop logic)...")
    trades = build_hs_atr_trades()
    print(f"  {len(trades)} H_S trades, {SAMPLE_START} -> {SAMPLE_END}  "
          f"(stopped: {100*trades['stopped'].mean():.1f}%)")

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

    print("\nComputing VIX-based predicted range and size multiplier per H_S trade "
          "(using the prior day's VIX close, strictly before entry)...")
    multipliers = []
    for d in trades["entry_date"]:
        v = prior_vix_close(vix_bounded, d)
        if v is None:
            multipliers.append(1.0)
            continue
        vz = (v - model["mean"]) / model["std"]
        pred = max(model["intercept"] + model["coef"] * vz, 1.0)
        multipliers.append(float(np.clip(target_range / pred, SIZE_MULT_FLOOR, SIZE_MULT_CEIL)))
    trades["size_multiplier"] = multipliers
    trades["scaled_net_pts"] = trades["net_pts"] * trades["size_multiplier"]
    print(f"  Size multiplier: mean={trades['size_multiplier'].mean():.3f}  "
          f"min={trades['size_multiplier'].min():.3f}  max={trades['size_multiplier'].max():.3f}")

    original = trades["net_pts"].to_numpy()
    scaled = trades["scaled_net_pts"].to_numpy()

    print("\n" + "=" * 78)
    print("COMPARISON: ORIGINAL (constant 1x size) vs. VIX-SCALED sizing -- H_S, ATR-stop variant")
    print("=" * 78)
    print(f"{'Metric':<38}{'Original':>18}{'VIX-scaled':>18}")
    print(f"{'Mean net pts/trade':<38}{original.mean():>18.3f}{scaled.mean():>18.3f}")
    print(f"{'Std net pts/trade':<38}{original.std():>18.3f}{scaled.std():>18.3f}")
    sharpe_o = original.mean() / original.std()
    sharpe_s = scaled.mean() / scaled.std()
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe_o:>18.4f}{sharpe_s:>18.4f}")
    print(f"{'Total net pts':<38}{original.sum():>18.2f}{scaled.sum():>18.2f}")
    orig_dd = max_drawdown(pd.Series(original).cumsum())
    scaled_dd = max_drawdown(pd.Series(scaled).cumsum())
    print(f"{'Max drawdown (pts, equity curve)':<38}{orig_dd:>18.2f}{scaled_dd:>18.2f}")
    print(f"{'Win rate':<38}{(original>0).mean()*100:>17.1f}%{(scaled>0).mean()*100:>17.1f}%")

    print("\n" + "=" * 78)
    print("PAIRED SIGNIFICANCE TESTS (run immediately, not as a separate follow-up this time)")
    print("=" * 78)
    diff_series = (scaled - original).tolist()
    mean_result = block_bootstrap_mean(diff_series, block_size=1, n_bootstrap=5000, seed=0)
    print(f"Paired mean P&L improvement: {mean_result.point_estimate:+.4f} pts, "
          f"95% CI [{mean_result.ci_low:+.4f}, {mean_result.ci_high:+.4f}], p={mean_result.p_value:.4f}, "
          f"significant={mean_result.significant_at_05}")
    sharpe_result = paired_sharpe_bootstrap(original, scaled, n_bootstrap=5000, seed=0)
    print(f"Paired Sharpe-ratio difference: {sharpe_result['point_estimate']:+.4f}, "
          f"95% CI [{sharpe_result['ci_low']:+.4f}, {sharpe_result['ci_high']:+.4f}], "
          f"p={sharpe_result['p_value']:.4f}, significant={sharpe_result['p_value'] < 0.05}")


if __name__ == "__main__":
    main()
