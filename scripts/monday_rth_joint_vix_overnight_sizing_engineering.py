"""Stage 2 engineering (RESEARCH_RULES.md 0.14): joint VIX+overnight-range-
conditioned position sizing for the already-validated Monday-RTH strategy
(`strategies/monday_rth_effect_mnq/`).

NOT a new Stage 1 hypothesis -- Monday-RTH is already validated (raw edge:
Hypotheses PP/QQ/RR/UU; assembled strategy: V1/V2/V3 stop-design
comparison, 2025-holdout-confirmed). Directly follows up on this project's
own disclosed finding that three prior VIX-ONLY sizing/stop-width
engineering attempts (this one's own single-predictor precursor,
`monday_rth_vix_scaled_sizing_engineering.py`; and two on H_S) all found
no significant benefit -- this attempt explicitly uses Hypothesis
OOOOOO's own now-much-stronger JOINT forecast (VIX + MNQ's own overnight/
Globex range, dev R^2=0.346, validation R^2=0.360, both individually
significant in all 5 years per PHASE10_HYPOTHESIS_OOOOOO_YEAR_BREAKDOWN.md)
in place of the earlier, weaker single-VIX forecast (dev R^2=0.167) --
testing whether a materially more explanatory forecast succeeds where the
weaker one failed, rather than assuming it will.

Reuses OOOOOO's own frozen dev-block regression exactly (refit here as a
consistency check against the already-published coefficients, not
re-tuned) and V3's own exact, unchanged Monday-RTH entry/exit/stop logic
(RESEARCH_RULES.md 0.11). Introduces no new free parameter search. Runs the proper
paired significance test in the same pass (not a separate later step),
per this project's own established H_S-family precedent.

Budget-free (Stage 2 engineering on an already-validated mechanism does
not consume the MNQ variant budget).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER
from scripts.overnight_compression_opening_direction_evidence_gathering import build_overnight_ranges
from scripts.phase5_hypothesis_oooooo_vix_overnight_range_joint_model import build_overnight_panel, build_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore

RTH_START = time(9, 30)
RTH_END = time(16, 0)
FIXED_STOP_PTS = 2.0 * 25.8171
SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
SIZE_MULT_FLOOR, SIZE_MULT_CEIL = 0.25, 4.0


def build_monday_trades() -> pd.DataFrame:
    """Reused verbatim from the already-established Monday-RTH V3 trade
    construction -- entry/exit/stop logic completely unchanged."""
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    m = build_corrected_trading_date(minute)
    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    trades = []
    for d, day_bars in sorted(rth_by_date.items()):
        if d.weekday() != 0 or len(day_bars) < 30:
            continue
        entry_price = day_bars["open"].iloc[0]
        stop_level = entry_price - FIXED_STOP_PTS
        after_entry = day_bars.iloc[1:]
        stop_hit = after_entry[after_entry["low"] <= stop_level]
        if len(stop_hit) > 0:
            exit_price = stop_level
        else:
            exit_price = day_bars["close"].iloc[-1]
        gross_pts = exit_price - entry_price
        trades.append({"date": d, "gross_pts": gross_pts})

    tr = pd.DataFrame(trades).sort_values("date").reset_index(drop=True)
    cost_pt = COST_TIERS_PT[PRIMARY_COST_TIER]
    tr["net_pts"] = tr["gross_pts"] - cost_pt
    return tr


def fit_oooooo_frozen_model(vix: pd.DataFrame, overnight_panel: pd.DataFrame):
    """Reproduces Hypothesis OOOOOO's own dev-block joint regression
    exactly, as a consistency check -- must match the already-published
    coefficients (VIX +22.0073, overnight +54.3219, up to floating-point
    precision). Not re-tuned for this new purpose."""
    panel = build_panel(vix, overnight_panel)
    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    vix_mean, vix_std = dev["vix_close"].mean(), dev["vix_close"].std()
    on_mean, on_std = dev["overnight_range"].mean(), dev["overnight_range"].std()
    vix_z = zscore(dev["vix_close"], vix_mean, vix_std)
    on_z = zscore(dev["overnight_range"], on_mean, on_std)
    X = sm.add_constant(pd.DataFrame({"vix_close_z": vix_z, "overnight_range_z": on_z}))
    model = sm.OLS(dev["rth_range"].to_numpy(), X).fit()
    return {
        "intercept": model.params["const"], "vix_coef": model.params["vix_close_z"],
        "on_coef": model.params["overnight_range_z"],
        "vix_mean": vix_mean, "vix_std": vix_std, "on_mean": on_mean, "on_std": on_std,
    }


def prior_vix_close(vix: pd.DataFrame, monday: date) -> float | None:
    prior = vix[vix["observation_date"] < pd.Timestamp(monday)]
    if len(prior) == 0:
        return None
    return float(prior.iloc[-1]["VIXCLS"])


def _self_test():
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-03"),
                              pd.Timestamp("2023-01-06")],
        "VIXCLS": [20.0, 21.0, 22.0],
    })
    assert prior_vix_close(synth_vix, date(2023, 1, 9)) == 22.0
    assert prior_vix_close(synth_vix, date(2023, 1, 6)) == 21.0
    print("Self-tests passed.")


def sharpe(x: pd.Series) -> float:
    return float(x.mean() / x.std()) if x.std() > 0 else float("nan")


def max_drawdown(equity: pd.Series) -> float:
    running_max = equity.cummax()
    return float((equity - running_max).min())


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


def main():
    _self_test()

    print("Loading Monday-RTH trades (V3's own frozen entry/exit/stop logic, unchanged)...")
    trades = build_monday_trades()
    print(f"  {len(trades)} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    print(f"Loading MNQ overnight-range panel {SAMPLE_START} -> {SAMPLE_END}...")
    overnight_panel = build_overnight_panel(SAMPLE_START, SAMPLE_END)

    print(f"Loading RTH-only 1-minute bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)

    print("Fitting OOOOOO's own frozen dev-block joint regression (consistency check)...")
    model = fit_oooooo_frozen_model(vix_bounded, overnight_panel)
    print(f"  intercept={model['intercept']:.4f}  vix_coef={model['vix_coef']:.4f}  "
          f"on_coef={model['on_coef']:.4f}")
    print("  (OOOOOO's own published dev-block coefficients: VIX +22.0073, overnight +54.3219 -- should match)")

    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()
    print(f"  Target range (dev-block mean actual RTH range, the sizing anchor): {target_range:.4f} pts")

    on_by_date = {row["date"].date() if hasattr(row["date"], "date") else row["date"]: row["overnight_range"]
                  for _, row in overnight_panel.iterrows()}

    print("\nComputing joint-model predicted range and size multiplier per Monday trade...")
    predicted_ranges, multipliers = [], []
    for d in trades["date"]:
        v = prior_vix_close(vix_bounded, d)
        on = on_by_date.get(d)
        if v is None or on is None:
            predicted_ranges.append(np.nan)
            multipliers.append(1.0)
            continue
        vz = (v - model["vix_mean"]) / model["vix_std"]
        onz = (on - model["on_mean"]) / model["on_std"]
        pred = model["intercept"] + model["vix_coef"] * vz + model["on_coef"] * onz
        pred = max(pred, 1.0)
        mult = np.clip(target_range / pred, SIZE_MULT_FLOOR, SIZE_MULT_CEIL)
        predicted_ranges.append(pred)
        multipliers.append(mult)

    trades["predicted_range"] = predicted_ranges
    trades["size_multiplier"] = multipliers
    trades["scaled_net_pts"] = trades["net_pts"] * trades["size_multiplier"]
    n_matched = trades["predicted_range"].notna().sum()
    print(f"  Matched {n_matched}/{len(trades)} trades to both VIX and overnight-range data")
    print(f"  Size multiplier: mean={trades['size_multiplier'].mean():.3f}  "
          f"min={trades['size_multiplier'].min():.3f}  max={trades['size_multiplier'].max():.3f}")

    print("\n" + "=" * 78)
    print("COMPARISON: ORIGINAL (constant 1x size) vs. JOINT-MODEL-SCALED sizing")
    print("=" * 78)
    orig = trades["net_pts"]
    scaled = trades["scaled_net_pts"]
    print(f"{'Metric':<38}{'Original':>18}{'Joint-scaled':>18}")
    print(f"{'Mean net pts/trade':<38}{orig.mean():>18.3f}{scaled.mean():>18.3f}")
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe(orig):>18.4f}{sharpe(scaled):>18.4f}")
    print(f"{'Total net pts':<38}{orig.sum():>18.2f}{scaled.sum():>18.2f}")
    print(f"{'Max drawdown (pts, equity curve)':<38}{max_drawdown(orig.cumsum()):>18.2f}{max_drawdown(scaled.cumsum()):>18.2f}")
    print(f"{'Win rate':<38}{(orig>0).mean()*100:>17.1f}%{(scaled>0).mean()*100:>17.1f}%")

    print("\n" + "=" * 78)
    print("SIGNIFICANCE TESTS (run in the same pass, per this project's own established H_S precedent)")
    print("=" * 78)
    diff_series = (scaled - orig).tolist()
    mean_result = block_bootstrap_mean(diff_series, block_size=1, n_bootstrap=5000, seed=0)
    print(f"TEST 1 -- Paired mean-P&L-improvement: {mean_result.point_estimate:+.4f} pts, "
          f"95% CI=[{mean_result.ci_low:+.4f},{mean_result.ci_high:+.4f}], p={mean_result.p_value:.4f}")

    sharpe_result = paired_sharpe_bootstrap(orig.to_numpy(), scaled.to_numpy())
    print(f"TEST 2 -- Paired Sharpe-ratio difference: {sharpe_result['point_estimate']:+.4f}, "
          f"95% CI=[{sharpe_result['ci_low']:+.4f},{sharpe_result['ci_high']:+.4f}], "
          f"p={sharpe_result['p_value']:.4f}")

    print("\nHonest summary: exploratory Stage 2 engineering + immediate significance check, not a new "
          "Stage 1 hypothesis, no pre-registered decision rule, reported exactly as it comes out.")


if __name__ == "__main__":
    main()
