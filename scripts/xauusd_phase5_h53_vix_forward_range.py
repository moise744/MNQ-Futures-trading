"""XAU/USD Phase 5 -- Hypothesis H53: equity VIX level on day t predicts
gold's own realized range on day t+1. Implements EXACTLY the frozen
pre-registration in `reports/XAUUSD_PHASE5_HYPOTHESIS_H53_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).

Explicitly distinct from H16 (contemporaneous VIX CHANGE vs. gold's own
RETURN DIRECTION, falsified) -- this tests VIX LEVEL vs. gold's own
FORWARD MAGNITUDE, the identical set of distinctions that already
separate H50 (GVZ) from a hypothetical direction/contemporaneous test.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_variant_budget import log_trial
from scripts.xauusd_phase5_h50_gvz_forward_range import build_daily_range

VIX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_vixcls.csv"

DEV_START = "2003-05-05"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 20


def build_panel(vix: pd.DataFrame, daily_range: pd.DataFrame) -> pd.DataFrame:
    """Pairs VIX's own close on day t with gold's own realized range on
    day t+1 -- identical lag discipline to H50's own build_panel."""
    v = vix.dropna(subset=["VIXCLS"]).copy()
    v["date"] = pd.to_datetime(v["observation_date"]).dt.normalize()
    v["target_date"] = v["date"] + pd.Timedelta(days=1)

    r = daily_range.copy()
    r["date"] = pd.to_datetime(r["date"]).dt.normalize()
    r_lookup = r.set_index("date")["range"]

    rows = []
    for _, row in v.iterrows():
        target = row["target_date"]
        found = None
        for _ in range(5):
            if target in r_lookup.index:
                found = target
                break
            target += pd.Timedelta(days=1)
        if found is None:
            continue
        rows.append({"vix_date": row["date"], "target_date": found,
                      "vix": row["VIXCLS"], "range": r_lookup.loc[found]})
    return pd.DataFrame(rows)


def run_gate(vix: pd.DataFrame, start: str, end: str, label: str):
    daily_range = build_daily_range(start, end)
    panel = build_panel(vix, daily_range)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(
        panel["vix"].tolist(), panel["range"].tolist(), block_size=BLOCK_SIZE,
    )
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value,
            "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: VIX_t must pair only with range_(t+1), never
    range_t -- verified BEFORE any real data is touched."""
    vix = pd.DataFrame({
        "observation_date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"]),
        "VIXCLS": [10.0, 20.0, 30.0, 40.0],
    })
    daily_range = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10"]),
        "range": [999.0, 1.0, 2.0, 3.0, 4.0],   # 999 is a decoy: must never pair with VIX's own 01-06 reading
    })
    panel = build_panel(vix, daily_range)
    assert len(panel) == 4, len(panel)
    row0 = panel[panel["vix_date"] == pd.Timestamp("2020-01-06")].iloc[0]
    assert row0["range"] == 1.0, row0["range"]
    result = block_bootstrap_correlation(panel["vix"].tolist(), panel["range"].tolist(), block_size=2)
    assert result.point_estimate > 0.99, result.point_estimate
    print("Self-test passed: VIX_t correctly paired with range_(t+1) only; correlation recovers the exact "
          "synthetic relationship.")


def main():
    _self_test()

    print(f"\nLoading VIX data from {VIX_PATH} ...")
    vix = pd.read_csv(VIX_PATH)

    dev_result, dev_panel = run_gate(vix, DEV_START, DEV_END, "GATE 1 -- DEV BLOCK (2003-05-05 to 2018-12-31)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result, valid_panel = None, None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2019-2022, genuinely blind)")
        valid_result, valid_panel = run_gate(vix, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["range"] - dev_panel["range"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="H53_vix_forward_range_xauusd",
        description="Equity VIX level on day t predicts gold's own realized range on day t+1 -- a "
                    "cross-asset volatility-spillover magnitude test, explicitly distinct from H16's own "
                    "falsified contemporaneous VIX-change/gold-return-direction test.",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2003_2018_then_validation_2019_2022_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="daily_range_demeaned",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
