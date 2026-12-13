"""XAU/USD Phase 5 -- Hypothesis H51: gold's own realized range on day t
predicts its own realized range on day t+1 (volatility clustering /
ARCH-style persistence). Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H51_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

DEV_START = "2003-05-05"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 20


def build_daily_range(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["range"] = daily["high"] - daily["low"]
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    return daily[["date", "range"]].reset_index(drop=True)


def build_panel(daily_range: pd.DataFrame) -> pd.DataFrame:
    """Pairs range_t with range_(t+1) -- consecutive rows of the ALREADY
    trading-day-only daily frame, so 'next row' is automatically the next
    genuine trading day (weekends/holidays are never rows in this frame),
    never a fixed calendar-day offset that could skip or double-count."""
    d = daily_range.reset_index(drop=True)
    return pd.DataFrame({
        "date_t": d["date"].iloc[:-1].values,
        "range_t": d["range"].iloc[:-1].values,
        "date_t1": d["date"].iloc[1:].values,
        "range_t1": d["range"].iloc[1:].values,
    })


def run_gate(start: str, end: str, label: str):
    daily_range = build_daily_range(start, end)
    panel = build_panel(daily_range)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(
        panel["range_t"].tolist(), panel["range_t1"].tolist(), block_size=BLOCK_SIZE,
    )
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value,
            "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: range_t must pair with range_(t+1) at
    consecutive trading-day rows only, and the correlation must recover an
    exact synthetic relationship -- verified BEFORE any real data."""
    daily_range = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10"]),
        "range": [1.0, 2.0, 3.0, 4.0, 5.0],
    })
    panel = build_panel(daily_range)
    assert len(panel) == 4, len(panel)
    row0 = panel.iloc[0]
    assert row0["range_t"] == 1.0 and row0["range_t1"] == 2.0
    assert pd.Timestamp(row0["date_t"]) == pd.Timestamp("2020-01-06")
    assert pd.Timestamp(row0["date_t1"]) == pd.Timestamp("2020-01-07")
    row3 = panel.iloc[3]
    assert row3["range_t"] == 4.0 and row3["range_t1"] == 5.0
    result = block_bootstrap_correlation(panel["range_t"].tolist(), panel["range_t1"].tolist(), block_size=2)
    assert result.point_estimate > 0.99, result.point_estimate
    print("Self-test passed: range_t correctly paired with range_(t+1) at consecutive trading-day rows only; "
          "correlation recovers the exact synthetic relationship.")


def main():
    _self_test()

    dev_result, dev_panel = run_gate(DEV_START, DEV_END, "GATE 1 -- DEV BLOCK (2003-05-05 to 2018-12-31)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result, valid_panel = None, None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2019-2022, genuinely blind)")
        valid_result, valid_panel = run_gate(VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["range_t1"] - dev_panel["range_t1"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="H51_own_range_persistence_xauusd",
        description="Gold's own realized range on day t predicts its own realized range on day t+1 -- "
                    "volatility clustering / ARCH-style persistence, the 'own history' half of the "
                    "MNQ track's own AAAAA/BBBBB pattern, never before tested on XAU/USD.",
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
