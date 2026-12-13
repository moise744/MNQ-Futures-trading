"""Phase 5 -- Hypothesis VVVV: CFTC COT short-side trader concentration vs.
forward intraday RTH range, net of Leveraged Money's own short-side %OI
level (a joint/multivariate specification). A genuinely new data source for
this session (COT, not OHLCV price geometry or MBO). Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_VVVV_PREREGISTRATION.md`, including a corrected,
causally-clean publish-lag definition (the Discovery-phase precursor work
used the report's own Tuesday as-of date directly, a genuine look-ahead
risk fixed here). Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"
RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
PUBLISH_LAG_DAYS = 3  # Tuesday as-of -> Friday public release


def next_monday_strictly_after(d: pd.Timestamp) -> pd.Timestamp:
    """First Monday strictly after d (weekday(): Mon=0)."""
    days_ahead = (7 - d.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    candidate = d + pd.Timedelta(days=days_ahead)
    while candidate.weekday() != 0:
        candidate += pd.Timedelta(days=1)
    return candidate


def build_daily_rth_range(rth: pd.DataFrame) -> pd.Series:
    """One row per trading_date: mean(high-low) across that day's RTH minutes
    is NOT what we want here -- we want the DAY's own high-low range (a
    single number per day), i.e. max(high) - min(low) for that RTH session."""
    g = rth.groupby("trading_date")
    daily_range = g["high"].max() - g["low"].min()
    return daily_range


def build_panel(cot: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    rows = []
    range_index = pd.to_datetime(daily_range.index)
    for _, row in cot.iterrows():
        as_of = pd.Timestamp(row["Report_Date_as_YYYY-MM-DD"])
        publish = as_of + pd.Timedelta(days=PUBLISH_LAG_DAYS)
        week_start = next_monday_strictly_after(publish)
        week_end = week_start + pd.Timedelta(days=4)  # Friday of that week

        mask = (range_index >= week_start) & (range_index <= week_end)
        window_vals = daily_range.to_numpy()[mask]
        if len(window_vals) < 3:
            continue

        rows.append({
            "as_of_date": as_of,
            "week_start": week_start,
            "conc_short": row["Conc_Net_LE_4_TDR_Short_All"],
            "lev_short_pct_oi": row["Lev_Money_Positions_Short_All"] / row["Open_Interest_All"],
            "fwd_rth_range": float(np.mean(window_vals)),
        })
    return pd.DataFrame(rows)


def zscore(x: pd.Series, mean: float, std: float) -> pd.Series:
    return (x - mean) / std


def run_joint_regression(panel: pd.DataFrame, conc_mean: float, conc_std: float,
                          lev_mean: float, lev_std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 15:
        print("  Too few observations to test meaningfully.")
        return None

    conc_z = zscore(panel["conc_short"], conc_mean, conc_std)
    lev_z = zscore(panel["lev_short_pct_oi"], lev_mean, lev_std)
    y = panel["fwd_rth_range"].to_numpy()

    X = sm.add_constant(pd.DataFrame({"conc_short_z": conc_z, "lev_short_pct_oi_z": lev_z}))
    model = sm.OLS(y, X).fit()

    conc_coef = model.params["conc_short_z"]
    conc_p = model.pvalues["conc_short_z"]
    lev_coef = model.params["lev_short_pct_oi_z"]
    lev_p = model.pvalues["lev_short_pct_oi_z"]

    print(f"  conc_short_z coefficient: {conc_coef:+.4f}  p={conc_p:.4f}")
    print(f"  lev_short_pct_oi_z (control) coefficient: {lev_coef:+.4f}  p={lev_p:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = (conc_coef > 0) and (conc_p < 0.05)
    print(f"  Gate (concentration coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "conc_coef": conc_coef, "conc_p": conc_p,
            "lev_coef": lev_coef, "lev_p": lev_p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification, run before the real trial (this session's
    established discipline)."""
    # next_monday_strictly_after: a Friday publish date should map to the
    # following Monday (3 days later), not the same week.
    fri = pd.Timestamp("2023-06-02")  # a real Friday
    assert fri.weekday() == 4
    nm = next_monday_strictly_after(fri)
    assert nm == pd.Timestamp("2023-06-05"), nm
    # A Monday input should map to the NEXT Monday (7 days later), not itself.
    mon = pd.Timestamp("2023-06-05")
    nm2 = next_monday_strictly_after(mon)
    assert nm2 == pd.Timestamp("2023-06-12"), nm2
    # A Tuesday as-of date + 3-day publish lag = Friday; next Monday after
    # that Friday should be 3 days later.
    as_of_tue = pd.Timestamp("2023-08-01")  # a Tuesday
    assert as_of_tue.weekday() == 1
    publish = as_of_tue + pd.Timedelta(days=PUBLISH_LAG_DAYS)
    assert publish.weekday() == 4, publish  # Friday
    ws = next_monday_strictly_after(publish)
    assert ws == pd.Timestamp("2023-08-07"), ws  # the Monday after that Friday

    # build_daily_rth_range: synthetic 2-day frame, verify true day range
    # (max high - min low across the day), not mean per-bar range.
    idx = pd.date_range("2023-01-03 14:30", periods=4, freq="1min", tz="UTC")
    synth = pd.DataFrame({
        "trading_date": [date(2023, 1, 3)] * 4,
        "high": [100.0, 101.5, 99.5, 100.2],
        "low": [99.8, 100.0, 98.0, 99.9],
    }, index=idx)
    dr = build_daily_rth_range(synth)
    assert abs(dr.loc[date(2023, 1, 3)] - (101.5 - 98.0)) < 1e-9, dr

    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading COT panel...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel (publish-lag-corrected forecast windows)...")
    panel = build_panel(cot, daily_range)
    panel["as_of_date"] = pd.to_datetime(panel["as_of_date"])
    dev_panel = panel[panel["as_of_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["as_of_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable weekly observations: {len(panel)} "
          f"(dev={len(dev_panel)}, validation={len(valid_panel)})")

    # Freeze z-score mean/std from the dev block only.
    conc_mean, conc_std = dev_panel["conc_short"].mean(), dev_panel["conc_short"].std()
    lev_mean, lev_std = dev_panel["lev_short_pct_oi"].mean(), dev_panel["lev_short_pct_oi"].std()

    dev_result = run_joint_regression(dev_panel, conc_mean, conc_std, lev_mean, lev_std,
                                       "GATE 1 -- DEV BLOCK JOINT REGRESSION")

    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, concentration coef positive AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_joint_regression(valid_panel, conc_mean, conc_std, lev_mean, lev_std,
                                             "GATE 2 -- VALIDATION BLOCK JOINT REGRESSION")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, concentration coef positive AND p<0.05): "
              f"{'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if valid_panel is None or len(valid_panel) == 0 or not gate1_pass \
        else len(dev_panel) + len(valid_panel)

    trial = log_trial(
        hypothesis_id="H_VVVV_cot_concentration_rth_range_mnq",
        description="CFTC COT short-side 4-largest-trader concentration vs. forward intraday RTH range, "
                    "net of Leveraged Money's own short-side %OI level (joint/multivariate OLS, "
                    "addressing the confound flagged in the prior Discovery-phase evidence-gathering "
                    "report). Fixes a genuine look-ahead risk in the Discovery-phase precursor scripts "
                    "(the report's own Tuesday as-of date was used directly instead of the true Friday "
                    "publish date) via a corrected, causally-clean forecast-window construction. A "
                    "genuinely new data source for this session (COT, not OHLCV or MBO). Fourteenth "
                    "hypothesis under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25).",
        parameters={"publish_lag_days": PUBLISH_LAG_DAYS, "dev_end": str(DEV_END),
                    "forecast_window": "first_monday_strictly_after_publish_through_that_fridays_rth"},
        fold_or_split="dev_2020_2023_then_validation_2024_weekly_cot",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="weekly_ols_residual",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
