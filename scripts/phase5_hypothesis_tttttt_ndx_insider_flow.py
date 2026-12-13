"""MNQ Phase 5 -- Hypothesis TTTTTT: the 20-trading-day rolling sum of net
insider-transaction count (open-market purchases minus sales) across a
basket of large, long-tenured Nasdaq-100 constituents, known as of the
prior close, predicts MNQ's own forward 10-day return -- a genuinely new
information source (SEC Form 4 insider trading, a primary source per
RESEARCH_RULES.md 0.15). This is deliberately this track's own FINAL trial under
the current 175-trial ceiling.
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_TTTTTT_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

INSIDER_PATH = Path(__file__).resolve().parent.parent / "data" / "sec_insider" / "ndx_insider_count_daily.csv"

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ROLLING_WINDOW = 20
FORWARD_HORIZON = 10
BLOCK_SIZE = 5


def load_insider_signal() -> pd.Series:
    """Net insider transaction count (P minus S) per calendar date, 20-day
    rolling SUM -- reused exactly as discovered during Discovery-phase
    due diligence (RESEARCH_RULES.md 0.11), not re-derived here."""
    df = pd.read_csv(INSIDER_PATH)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    net_count = df.set_index("date")["net_count"]
    return net_count.rolling(ROLLING_WINDOW, min_periods=5).sum().dropna()


def build_daily_close(start: date, end: date) -> pd.Series:
    rth = build_rth_bars(start, end)
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily_close = rth.groupby("trading_date")["close"].last().sort_index()
    daily_close.index = pd.to_datetime(daily_close.index)
    return daily_close


def build_panel(insider_signal: pd.Series, start: date, end: date) -> pd.DataFrame:
    """Pairs the insider signal's own most recent reading STRICTLY BEFORE
    day t with MNQ's own return from day t's close to the close 10
    trading days later -- never using information not yet known at day
    t's own start."""
    daily_close = build_daily_close(start, end)
    dates = daily_close.index.sort_values()
    rows = []
    for i in range(len(dates)):
        j = i + FORWARD_HORIZON
        if j >= len(dates):
            continue
        t = dates[i]
        before = insider_signal.index[insider_signal.index < t]
        if len(before) == 0:
            continue
        signal_date = before[-1]
        fwd_ret = (daily_close.iloc[j] - daily_close.iloc[i]) / daily_close.iloc[i]
        rows.append({"date": t, "signal_date": signal_date,
                      "insider_signal": insider_signal.loc[signal_date], "fwd_ret": fwd_ret})
    return pd.DataFrame(rows)


def run_gate(insider_signal: pd.Series, start: date, end: date, label: str):
    panel = build_panel(insider_signal, start, end)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["insider_signal"].tolist(), panel["fwd_ret"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: the insider signal reading used for MNQ
    trading day t must be the most recent reading STRICTLY BEFORE t
    (never same-day or later), and the target must be the return from
    day t's own close to the close exactly FORWARD_HORIZON trading days
    later -- verified with a small synthetic series before real data is
    touched."""
    insider_signal = pd.Series(
        {pd.Timestamp("2020-01-05"): 3.0,
         pd.Timestamp("2020-01-06"): 999.0},  # decoy, must never leak into Jan-6's own target row
        name="insider_signal",
    )
    daily_close = pd.Series(
        {pd.Timestamp(d): v for d, v in zip(
            ["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10",
             "2020-01-13", "2020-01-14", "2020-01-15", "2020-01-16", "2020-01-17", "2020-01-21"],
            [100.0, 101.0, 102.0, 103.0, 104.0, 105.0, 106.0, 107.0, 108.0, 109.0, 121.0],
        )}
    )
    dates = daily_close.index.sort_values()
    rows = []
    for i in range(len(dates)):
        j = i + 10
        if j >= len(dates):
            continue
        t = dates[i]
        before = insider_signal.index[insider_signal.index < t]
        if len(before) == 0:
            continue
        signal_date = before[-1]
        fwd_ret = (daily_close.iloc[j] - daily_close.iloc[i]) / daily_close.iloc[i]
        rows.append({"date": t, "signal_date": signal_date, "insider_signal": insider_signal.loc[signal_date], "fwd_ret": fwd_ret})
    panel = pd.DataFrame(rows)
    assert len(panel) == 1, len(panel)
    row = panel.iloc[0]
    assert abs(row["insider_signal"] - 3.0) < 1e-9, row["insider_signal"]  # Jan-5's reading, NOT the Jan-6 decoy
    assert abs(row["fwd_ret"] - (121.0 - 100.0) / 100.0) < 1e-9, row["fwd_ret"]  # 10 trading days forward
    print("Self-test passed: MNQ day t correctly paired ONLY with the insider signal reading STRICTLY BEFORE "
          "t, and the target correctly spans exactly 10 trading days forward, never a decoy or same-day value.")


def main():
    _self_test()

    print(f"\nLoading NDX insider-flow data from {INSIDER_PATH} ...")
    insider_signal = load_insider_signal()

    dev_result, dev_panel = run_gate(insider_signal, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block)")
        valid_result, valid_panel = run_gate(insider_signal, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted POSITIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["fwd_ret"] - dev_panel["fwd_ret"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="TTTTTT_ndx_insider_flow_mnq",
        description="20-day rolling sum of net NDX-constituent insider-transaction count (open-market "
                    "purchases minus sales, SEC Form 4 bulk data, a genuine primary source per RESEARCH_RULES.md "
                    "0.15), known as of the prior close, predicts MNQ's own forward 10-day return -- the "
                    "track's own FINAL trial under the current 175-trial ceiling.",
        parameters={"dev_end": str(DEV_END), "gate1_passed": bool(gate1_pass), "gate2_passed": bool(gate2_pass),
                    "rolling_window": ROLLING_WINDOW, "forward_horizon": FORWARD_HORIZON, "block_size": BLOCK_SIZE},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="10d_demeaned_forward_return",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
