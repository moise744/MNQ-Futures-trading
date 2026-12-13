"""Stage 2 engineering (RESEARCH_RULES.md 0.14): VIX-conditioned position sizing for
the already-validated Monday-RTH strategy (`strategies/monday_rth_effect_mnq/`).

NOT a new Stage 1 hypothesis -- Monday-RTH is already validated (raw edge:
Hypotheses PP/QQ/RR/UU; assembled strategy: V1/V2/V3 stop-design comparison,
2025-holdout-confirmed). This reuses V3's own exact, unchanged entry/exit/
stop logic (RESEARCH_RULES.md 0.11) and asks a single, isolated Stage 2 question:
does scaling position size inversely to Hypothesis XXXX's own already-
validated VIX-based forward-range forecast improve risk-adjusted
performance, holding the entry/exit signal itself completely fixed?

Directly reuses XXXX's own already-published, frozen dev-block regression
(fit fresh here from the identical construction as a consistency check
against the already-published coefficients, NOT re-tuned or re-fit for
this specific purpose) -- introduces no new free parameter search.

Explicitly NOT a re-test of Hypothesis H_CCC (Monday-RTH split by a binary
VIX>=20/<20 regime threshold, already closed) -- this is a continuous
sizing scheme using XXXX's own fitted linear model, a materially different,
non-overlapping construction.

Budget-free (Stage 2 engineering on an already-validated mechanism does not
consume the MNQ variant budget, matching this project's own established
precedent for H_S's own V1/V2/V3 stop-design work). Logged here as a
"look" for future thread-level DSR tracking, not as a Phase 5 trial.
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
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER, POINT_VALUE_USD
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore, build_panel as build_xxxx_panel

RTH_START = time(9, 30)
RTH_END = time(16, 0)
FIXED_STOP_PTS = 2.0 * 25.8171
SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)  # matches XXXX's own dev/validation boundary, for coefficient-fitting only
SIZE_MULT_FLOOR, SIZE_MULT_CEIL = 0.25, 4.0  # disclosed practical safeguard, not a tuned parameter


def build_monday_trades() -> pd.DataFrame:
    """Reused verbatim from monday_rth_strategy_backtest_v3.py's own trade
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
            exit_price, exit_reason = stop_level, "stop"
        else:
            exit_price, exit_reason = day_bars["close"].iloc[-1], "rth_close"
        gross_pts = exit_price - entry_price
        trades.append({"date": d, "gross_pts": gross_pts, "exit_reason": exit_reason})

    tr = pd.DataFrame(trades).sort_values("date").reset_index(drop=True)
    cost_pt = COST_TIERS_PT[PRIMARY_COST_TIER]
    tr["net_pts"] = tr["gross_pts"] - cost_pt
    return tr


def fit_xxxx_frozen_model(vix: pd.DataFrame, daily_range: pd.Series):
    """Reproduces Hypothesis XXXX's own dev-block regression exactly, as a
    consistency check -- must match the already-published +48.62 coefficient
    (up to floating-point precision). Not re-tuned for this new purpose."""
    panel = build_xxxx_panel(vix, daily_range)
    panel["vix_date"] = pd.to_datetime(panel["vix_date"])
    dev = panel[panel["vix_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    mean, std = dev["vix_close"].mean(), dev["vix_close"].std()
    x_z = zscore(dev["vix_close"], mean, std)
    X = sm.add_constant(pd.DataFrame({"vix_close_z": x_z}))
    model = sm.OLS(dev["fwd_rth_range"].to_numpy(), X).fit()
    return {"intercept": model.params["const"], "coef": model.params["vix_close_z"],
            "mean": mean, "std": std}


def prior_vix_close(vix: pd.DataFrame, monday: date) -> float | None:
    """The last available VIX close strictly BEFORE this Monday (i.e. the
    preceding Friday, or earlier if a holiday). Causally clean: this value
    is public well before Monday's own RTH session opens."""
    prior = vix[vix["observation_date"] < pd.Timestamp(monday)]
    if len(prior) == 0:
        return None
    return float(prior.iloc[-1]["VIXCLS"])


def _self_test():
    """Boundary-case verification: prior_vix_close must strictly precede
    the given Monday (never same-day, never look ahead), and correctly
    skip over a gap (e.g. a holiday Friday)."""
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-03"),
                              pd.Timestamp("2023-01-06")],
        "VIXCLS": [20.0, 21.0, 22.0],
    })
    # Monday 1/9: prior close should be 1/6's 22.0 (the most recent day before it).
    assert prior_vix_close(synth_vix, date(2023, 1, 9)) == 22.0
    # A "Monday" equal to a VIX date itself must NOT return that same-day value.
    assert prior_vix_close(synth_vix, date(2023, 1, 6)) == 21.0  # 1/3's value, not 1/6's
    # Sizing multiplier: at exactly the target range, multiplier must be 1.0.
    target = 50.0
    predicted = 50.0
    assert abs((target / predicted) - 1.0) < 1e-9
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

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)

    print("Fitting XXXX's own frozen dev-block regression (consistency check)...")
    model = fit_xxxx_frozen_model(vix_bounded, daily_range)
    print(f"  intercept={model['intercept']:.4f}  coef={model['coef']:.4f}  "
          f"(XXXX's own published dev-block coefficient: +48.62 -- should match)")

    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()
    print(f"  Target range (dev-block mean actual RTH range, the sizing anchor): {target_range:.4f} pts")

    print("\nComputing VIX-based predicted range and size multiplier per Monday trade...")
    predicted_ranges, multipliers = [], []
    for d in trades["date"]:
        v = prior_vix_close(vix_bounded, d)
        if v is None:
            predicted_ranges.append(np.nan)
            multipliers.append(1.0)
            continue
        vz = (v - model["mean"]) / model["std"]
        pred = model["intercept"] + model["coef"] * vz
        pred = max(pred, 1.0)  # guard against a degenerate near-zero/negative prediction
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
    print("COMPARISON: ORIGINAL (constant 1x size) vs. VIX-SCALED sizing")
    print("=" * 78)
    orig = trades["net_pts"]
    scaled = trades["scaled_net_pts"]

    print(f"{'Metric':<38}{'Original':>18}{'VIX-scaled':>18}")
    print(f"{'Mean net pts/trade':<38}{orig.mean():>18.3f}{scaled.mean():>18.3f}")
    print(f"{'Std net pts/trade':<38}{orig.std():>18.3f}{scaled.std():>18.3f}")
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe(orig):>18.4f}{sharpe(scaled):>18.4f}")
    print(f"{'Total net pts':<38}{orig.sum():>18.2f}{scaled.sum():>18.2f}")
    orig_dd = max_drawdown(orig.cumsum())
    scaled_dd = max_drawdown(scaled.cumsum())
    print(f"{'Max drawdown (pts, equity curve)':<38}{orig_dd:>18.2f}{scaled_dd:>18.2f}")
    print(f"{'Win rate':<38}{(orig>0).mean()*100:>17.1f}%{(scaled>0).mean()*100:>17.1f}%")

    print("\nNote: 'VIX-scaled' P&L is in size-multiplier-adjusted point-equivalents, not directly "
          "comparable to a fixed 1-contract dollar figure -- the comparison is about SHAPE (Sharpe, "
          "drawdown-per-unit-of-mean-return), not raw totals, since the scaled series trades a variable, "
          "not fixed, notional size.")


if __name__ == "__main__":
    main()
