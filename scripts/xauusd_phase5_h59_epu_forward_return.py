"""XAU/USD Phase 5 -- Hypothesis H59: US Economic Policy Uncertainty (EPU)
index level in month m predicts gold's own return in month m+1.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H59_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample

EPU_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "epu_monthly.csv"

DEV_START = "2003-05-05"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 3


def build_monthly_gold_returns(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date").reset_index(drop=True)
    monthly_close = daily.set_index("date")["close"].resample("M").last()
    monthly_return = monthly_close.diff() / monthly_close.shift(1)  # simple monthly % return
    out = pd.DataFrame({"month_end": monthly_return.index, "gold_return": monthly_return.values}).dropna()
    out["month_start"] = out["month_end"].dt.to_period("M").dt.to_timestamp()
    return out.reset_index(drop=True)


def build_panel(epu: pd.DataFrame, gold_monthly: pd.DataFrame) -> pd.DataFrame:
    """Pairs EPU's own reading for month m with gold's own return for
    month m+1 -- never the same month's own contemporaneous return."""
    e = epu.copy()
    e["date"] = pd.to_datetime(e["date"])
    e["target_month"] = e["date"] + pd.DateOffset(months=1)

    g_lookup = gold_monthly.set_index("month_start")["gold_return"]

    rows = []
    for _, row in e.iterrows():
        target = row["target_month"]
        if target not in g_lookup.index:
            continue
        rows.append({"epu_month": row["date"], "target_month": target,
                      "epu": row["epu"], "gold_return": g_lookup.loc[target]})
    return pd.DataFrame(rows)


def run_gate(epu: pd.DataFrame, start: str, end: str, label: str):
    gold_monthly = build_monthly_gold_returns(start, end)
    e = epu[(epu["date"] >= pd.Timestamp(start)) & (epu["date"] <= pd.Timestamp(end))]
    panel = build_panel(e, gold_monthly)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 20:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["epu"].tolist(), panel["gold_return"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: EPU for month m must pair ONLY with gold's
    own return for month m+1, never month m's own contemporaneous
    return -- verified BEFORE any real data is touched."""
    epu = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-01", "2020-02-01", "2020-03-01"]),
        "epu": [50.0, 200.0, 300.0],
    })
    gold_monthly = pd.DataFrame({
        "month_start": pd.to_datetime(["2020-01-01", "2020-02-01", "2020-03-01", "2020-04-01"]),
        "gold_return": [0.99, 0.01, 0.02, 0.03],  # 0.99 on Jan is a decoy, must never pair with EPU's own Jan reading
    })
    panel = build_panel(epu, gold_monthly)
    assert len(panel) == 3, len(panel)
    row0 = panel[panel["epu_month"] == pd.Timestamp("2020-01-01")].iloc[0]
    assert abs(row0["gold_return"] - 0.01) < 1e-9, row0["gold_return"]  # Feb's return, not Jan's own decoy
    print("Self-test passed: EPU for month m correctly paired ONLY with gold's own month (m+1) return, "
          "never month m's own contemporaneous return.")


def main():
    _self_test()

    print(f"\nLoading EPU data from {EPU_PATH} ...")
    epu = pd.read_csv(EPU_PATH, parse_dates=["date"])

    dev_result, dev_panel = run_gate(epu, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(epu, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted POSITIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["gold_return"] - dev_panel["gold_return"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    from engine.xauusd_variant_budget import log_trial
    log_trial(
        hypothesis_id="H59_epu_forward_return_xauusd",
        description="US Economic Policy Uncertainty (EPU) index level in month m predicts gold's own "
                    "return in month m+1 -- a genuinely new academic macro-uncertainty data source, "
                    "predicted positive per established EPU-gold literature.",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2003_2018_then_validation_2019_2022_monthly",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="monthly_demeaned_gold_return",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
