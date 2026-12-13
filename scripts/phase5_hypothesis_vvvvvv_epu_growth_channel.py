"""MNQ Phase 5 -- Hypothesis VVVVVV: US Economic Policy Uncertainty (EPU)
index level in month m predicts MNQ's own return in month m+1, via a
growth/discount-rate channel (distinct from Hypothesis H59's own
safe-haven-inflow channel already tested and closed for gold on the
XAU/USD track). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_VVVVVV_PREREGISTRATION.md`. Nothing here may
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
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import build_daily_close

EPU_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "epu_monthly.csv"

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
BLOCK_SIZE = 3


def load_epu() -> pd.DataFrame:
    df = pd.read_csv(EPU_PATH)
    df["date"] = pd.to_datetime(df["date"])
    df = df.dropna(subset=["epu"]).sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return df


def build_monthly_mnq_returns(start: date, end: date) -> pd.DataFrame:
    daily_close = build_daily_close(start, end)
    monthly_close = daily_close.resample("M").last()
    monthly_return = monthly_close.diff() / monthly_close.shift(1)
    out = pd.DataFrame({"month_end": monthly_return.index, "mnq_return": monthly_return.values}).dropna()
    out["month_start"] = out["month_end"].dt.to_period("M").dt.to_timestamp()
    return out.reset_index(drop=True)


def build_panel(epu: pd.DataFrame, mnq_monthly: pd.DataFrame) -> pd.DataFrame:
    """Pairs EPU's own reading for month m with MNQ's own return for
    month m+1 -- never the same month's own contemporaneous return."""
    e = epu.copy()
    e["target_month"] = e["date"] + pd.DateOffset(months=1)
    lookup = mnq_monthly.set_index("month_start")["mnq_return"]
    rows = []
    for _, row in e.iterrows():
        target = row["target_month"]
        if target not in lookup.index:
            continue
        rows.append({"epu_month": row["date"], "target_month": target,
                      "epu": row["epu"], "mnq_return": lookup.loc[target]})
    return pd.DataFrame(rows)


def run_gate(epu: pd.DataFrame, start: date, end: date, label: str):
    mnq_monthly = build_monthly_mnq_returns(start, end)
    panel = build_panel(epu, mnq_monthly)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 12:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["epu"].tolist(), panel["mnq_return"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate < 0 and result.p_value < 0.05
    print(f"  Gate (negative AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: EPU's own reading for month m must be paired
    ONLY with MNQ's return for month m+1 -- never the same month, and
    never a decoy adjacent-month reading."""
    epu = pd.DataFrame({"date": pd.to_datetime(["2020-01-01", "2020-02-01"]), "epu": [100.0, 999.0]})
    mnq_monthly = pd.DataFrame({
        "month_start": pd.to_datetime(["2020-01-01", "2020-02-01", "2020-03-01"]),
        "mnq_return": [0.05, -0.10, 0.20],
    })
    panel = build_panel(epu, mnq_monthly)
    # Jan-2020 EPU (100.0) should pair with Feb-2020's own MNQ return (-0.10), NOT Jan's own (0.05) or the
    # Feb-2020 EPU decoy (999.0)'s own target (March, 0.20).
    row = panel[panel["epu_month"] == pd.Timestamp("2020-01-01")].iloc[0]
    assert abs(row["epu"] - 100.0) < 1e-9, row["epu"]
    assert abs(row["mnq_return"] - (-0.10)) < 1e-9, row["mnq_return"]
    assert row["target_month"] == pd.Timestamp("2020-02-01"), row["target_month"]
    print("Self-test passed: EPU month m correctly paired ONLY with MNQ's own return for month m+1, never "
          "the same month's own contemporaneous return or a decoy.")


def main():
    _self_test()

    print(f"\nLoading EPU monthly index from {EPU_PATH} ...")
    epu = load_epu()

    dev_result, dev_panel = run_gate(epu, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block)")
        valid_result, valid_panel = run_gate(epu, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted NEGATIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["mnq_return"] - dev_panel["mnq_return"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="VVVVVV_epu_growth_channel_mnq",
        description="US Economic Policy Uncertainty (EPU) index level in month m predicts MNQ's own "
                    "return in month m+1 via a growth/discount-rate channel -- distinct from Hypothesis "
                    "H59's own safe-haven-inflow channel already tested and closed for gold on the XAU/USD "
                    "track (RESEARCH_RULES.md 0.12 non-transfer principle: a fresh test, different instrument, "
                    "different mechanism, different predicted sign).",
        parameters={"dev_end": str(DEV_END), "gate1_passed": bool(gate1_pass), "gate2_passed": bool(gate2_pass),
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="1m_demeaned_forward_return",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
