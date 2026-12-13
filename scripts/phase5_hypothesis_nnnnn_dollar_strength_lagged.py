"""Phase 5 -- Hypothesis NNNNN: Dollar strength (DTWEXBGS), LAGGED
(forward-predictive) version -- does day t's dollar change predict MNQ's
own return on the NEXT available trading day, t+1? Genuinely distinct from
Hypothesis JJJ (same-day, contemporaneous), directly resolving JJJ's own
explicitly-disclosed same-day-vs-lagged caveat. Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_NNNNN_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DTWEXBGS_PATH = "data/external_macro/fred_dtwexbgs.csv"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    daily_close = rth.groupby("trading_date")["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    return daily_close.sort_index()


def build_panel(dxy: pd.DataFrame, daily_close: pd.Series) -> pd.DataFrame:
    """One row per DTWEXBGS observation date t: dollar_change[t] paired
    with MNQ's own log return realized on the NEXT AVAILABLE trading day
    strictly after t (genuinely sequential -- correctly skips weekends/
    holidays on both sides, never day t's own contemporaneous return)."""
    d = dxy.sort_values("observation_date").reset_index(drop=True)
    d["dollar_change"] = d["DTWEXBGS"].diff()

    dc_dates = daily_close.index
    rows = []
    for _, row in d.iterrows():
        if pd.isna(row["dollar_change"]):
            continue
        t = pd.Timestamp(row["observation_date"])
        later = dc_dates[dc_dates > t]
        if len(later) == 0:
            continue
        next_day = later[0]
        prior_close_idx = dc_dates.get_indexer([next_day])[0]
        if prior_close_idx < 1:
            continue
        prior_close = daily_close.iloc[prior_close_idx - 1]
        fwd_close = daily_close.loc[next_day]
        if prior_close <= 0 or fwd_close <= 0:
            continue
        fwd_ret = np.log(fwd_close) - np.log(prior_close)
        rows.append({"date": t, "dollar_change": row["dollar_change"], "fwd_ret": fwd_ret})
    return pd.DataFrame(rows)


def run_gate(panel: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 10:
        print("  Too few observations to test meaningfully.")
        return None
    res = block_bootstrap_correlation(panel["dollar_change"].tolist(), panel["fwd_ret"].tolist(),
                                       block_size=1, n_bootstrap=5000, seed=0)
    print(f"  r={res.point_estimate:+.4f}  p={res.p_value:.4f}  CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    gate_pass = res.point_estimate < 0 and res.p_value < ALPHA
    print(f"  Gate (negative AND p<{ALPHA}): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": res.point_estimate, "p": res.p_value, "n": len(panel),
            "series": panel["fwd_ret"].tolist()}


def _self_test():
    # (a) next-available-trading-day lookup correctly skips a weekend:
    # a Friday dollar_change maps to the FOLLOWING Monday's MNQ return,
    # never Saturday/Sunday which don't exist in daily_close.
    daily_close = pd.Series(
        [100.0, 101.0, 99.0, 103.0],
        index=pd.to_datetime(["2023-01-02", "2023-01-03", "2023-01-04", "2023-01-06"]),  # Fri->Mon gap (01-05 missing)
    )
    dxy = pd.DataFrame({
        "observation_date": [date(2023, 1, 3), date(2023, 1, 4)],
        "DTWEXBGS": [100.0, 100.5],  # diff on 01-04 row = +0.5
    })
    panel = build_panel(dxy, daily_close)
    # dxy row for 2023-01-04 (dollar_change=+0.5) -> next available trading day after 2023-01-04 is 2023-01-06
    # -> fwd_ret = ln(103.0) - ln(99.0) (the close immediately BEFORE 2023-01-06, i.e. 2023-01-04's own close)
    row = panel[panel["date"] == pd.Timestamp("2023-01-04")]
    assert len(row) == 1, panel
    expected = np.log(103.0) - np.log(99.0)
    assert abs(row.iloc[0]["fwd_ret"] - expected) < 1e-9, (row, expected)

    # (b) a synthetic negatively-correlated LAGGED series is detected as significant.
    rng = np.random.default_rng(0)
    x = rng.normal(size=300)
    y = -0.5 * x + rng.normal(scale=0.4, size=300)
    synth = pd.DataFrame({"dollar_change": x, "fwd_ret": y})
    res = run_gate(synth, "SELF-TEST: synthetic negative lagged correlation")
    assert res is not None and res["gate_pass"], res

    print("\nSelf-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END} (RTH-only)...")
    rth = build_rth_bars(DEV_START, VALID_END)
    daily_close = build_daily_closes(rth)

    dxy_raw = pd.read_csv(DTWEXBGS_PATH, parse_dates=["observation_date"])
    dxy_raw["observation_date"] = dxy_raw["observation_date"].dt.date
    dxy_raw = dxy_raw[(dxy_raw["observation_date"] >= DEV_START) & (dxy_raw["observation_date"] <= VALID_END)]

    panel = build_panel(dxy_raw, daily_close)
    panel["date_ts"] = pd.to_datetime(panel["date"])

    dev_panel = panel[(panel["date_ts"] >= pd.Timestamp(DEV_START)) & (panel["date_ts"] <= pd.Timestamp(DEV_END))]
    valid_panel = panel[(panel["date_ts"] >= pd.Timestamp(VALID_START)) & (panel["date_ts"] <= pd.Timestamp(VALID_END))]

    dev_result = run_gate(dev_panel, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, negative AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        valid_result = run_gate(valid_panel, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, negative AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["series"] if valid_result else
                      (dev_result["series"] if dev_result else [0.0, 0.0, 0.0]))
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    log_trial(
        hypothesis_id="H_NNNNN_dollar_strength_lagged_mnq",
        description="Dollar strength (DTWEXBGS) LAGGED version: day t's dollar change vs. MNQ's own return "
                    "on the next available trading day t+1 -- genuinely distinct from Hypothesis JJJ's own "
                    "same-day contemporaneous test, directly resolving JJJ's own disclosed same-day-vs-lagged "
                    "caveat. A raw-edge correlation test only, no materiality/execution claim.",
        parameters={"alpha": ALPHA},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="fwd_1day_return",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
