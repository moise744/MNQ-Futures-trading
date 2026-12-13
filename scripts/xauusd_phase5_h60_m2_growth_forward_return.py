"""XAU/USD Phase 5 -- Hypothesis H60: M2 money supply YEAR-OVER-YEAR growth
rate in month m predicts gold's own return in month m+1 (the classic
"monetary debasement" gold hedge thesis).
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H60_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample

M2_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_m2sl.csv"

DEV_START = "2003-05-05"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 3


def build_monthly_gold_returns(start: str, end: str) -> pd.DataFrame:
    """Reuses H59's own already-verified construction unchanged (RESEARCH_RULES.md 0.11)."""
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date").reset_index(drop=True)
    monthly_close = daily.set_index("date")["close"].resample("M").last()
    monthly_return = monthly_close.diff() / monthly_close.shift(1)
    out = pd.DataFrame({"month_end": monthly_return.index, "gold_return": monthly_return.values}).dropna()
    out["month_start"] = out["month_end"].dt.to_period("M").dt.to_timestamp()
    return out.reset_index(drop=True)


def build_m2_yoy_growth(m2_path: Path) -> pd.DataFrame:
    df = pd.read_csv(m2_path)
    df.columns = ["date", "m2sl"]
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["m2_yoy_growth"] = df["m2sl"].pct_change(12)
    return df.dropna(subset=["m2_yoy_growth"]).reset_index(drop=True)


def build_panel(m2: pd.DataFrame, gold_monthly: pd.DataFrame) -> pd.DataFrame:
    """Pairs M2's own YoY growth for month m with gold's own return for
    month m+1 -- never the same month's own contemporaneous return."""
    m = m2.copy()
    m["target_month"] = m["date"] + pd.DateOffset(months=1)

    g_lookup = gold_monthly.set_index("month_start")["gold_return"]

    rows = []
    for _, row in m.iterrows():
        target = row["target_month"]
        if target not in g_lookup.index:
            continue
        rows.append({"m2_month": row["date"], "target_month": target,
                      "m2_yoy_growth": row["m2_yoy_growth"], "gold_return": g_lookup.loc[target]})
    return pd.DataFrame(rows)


def run_gate(m2: pd.DataFrame, start: str, end: str, label: str):
    gold_monthly = build_monthly_gold_returns(start, end)
    m = m2[(m2["date"] >= pd.Timestamp(start)) & (m2["date"] <= pd.Timestamp(end))]
    panel = build_panel(m, gold_monthly)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 20:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["m2_yoy_growth"].tolist(), panel["gold_return"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: M2 YoY growth for month m must pair ONLY with
    gold's own return for month m+1, never month m's own contemporaneous
    return -- verified BEFORE any real data is touched."""
    m2 = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-01", "2020-02-01", "2020-03-01"]),
        "m2_yoy_growth": [0.05, 0.20, 0.25],
    })
    gold_monthly = pd.DataFrame({
        "month_start": pd.to_datetime(["2020-01-01", "2020-02-01", "2020-03-01", "2020-04-01"]),
        "gold_return": [0.99, 0.01, 0.02, 0.03],  # 0.99 on Jan is a decoy, must never pair with M2's own Jan reading
    })
    panel = build_panel(m2, gold_monthly)
    assert len(panel) == 3, len(panel)
    row0 = panel[panel["m2_month"] == pd.Timestamp("2020-01-01")].iloc[0]
    assert abs(row0["gold_return"] - 0.01) < 1e-9, row0["gold_return"]  # Feb's return, not Jan's own decoy
    print("Self-test passed: M2 YoY growth for month m correctly paired ONLY with gold's own month (m+1) "
          "return, never month m's own contemporaneous return.")


def main():
    _self_test()

    print(f"\nLoading M2SL data from {M2_PATH} ...")
    m2 = build_m2_yoy_growth(M2_PATH)

    dev_result, dev_panel = run_gate(m2, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(m2, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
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
        hypothesis_id="H60_m2_growth_forward_return_xauusd",
        description="M2 money supply year-over-year growth rate in month m predicts gold's own return "
                    "in month m+1 -- the classic monetary-debasement gold hedge thesis, a genuinely new "
                    "data source and mechanism family distinct from breakeven inflation expectations "
                    "and real yields.",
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
