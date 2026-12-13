"""Phase 5 formal test -- Hypothesis NNNNNN (MNQ's own overnight/Globex
session realized range predicts the SAME trading day's own forward RTH
range).

See reports/PHASE5_HYPOTHESIS_NNNNNN_PREREGISTRATION.md for the full,
frozen mechanism, construction, and decision gates. Reuses
build_overnight_ranges and build_daily_rth_range unchanged from their own
already-verified source modules (RESEARCH_RULES.md 0.11).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.variant_budget import log_trial
from scripts.overnight_compression_opening_direction_evidence_gathering import build_overnight_ranges
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def build_panel(start: date, end: date) -> pd.DataFrame:
    rth = build_rth_bars(start, end)
    trading_dates = sorted(rth["trading_date"].unique())
    daily_range = build_daily_rth_range(rth)

    full_minute = load_continuous_front_month(start, end)
    overnight = build_overnight_ranges(full_minute, trading_dates)
    overnight["date"] = pd.to_datetime(overnight["date"])

    dr = daily_range.reset_index()
    dr.columns = ["date", "rth_range"]
    dr["date"] = pd.to_datetime(dr["date"])

    panel = overnight.merge(dr, on="date", how="inner")
    return panel


def run_gate(panel: pd.DataFrame, label: str) -> dict:
    r, p = stats.pearsonr(panel["overnight_range"], panel["rth_range"])
    passed = bool((r > 0) and (p < ALPHA))
    print(f"\n{label}: n={len(panel)}  r={r:+.4f}  p={p:.6f}  -> {'PASS' if passed else 'FAIL'}")
    return {"n": len(panel), "r": float(r), "p": float(p), "passed": passed,
            "series": [float(x) for x in panel["rth_range"].tolist()]}


def main():
    print(f"\n{'='*90}\nGATE 1: Development block ({DEV_START} -> {DEV_END})\n{'='*90}")
    dev_panel = build_panel(DEV_START, DEV_END)
    gate1 = run_gate(dev_panel, "Gate 1 (dev 2020-2023)")

    if not gate1["passed"]:
        print("\nGate 1 FAILED -- per the frozen pre-registration, Gate 2 (validation) is NOT examined.")
        overall_supported = False
        gate2 = None
    else:
        print(f"\n{'='*90}\nGATE 2: Validation block ({VALID_START} -> {VALID_END}), genuinely blind\n{'='*90}")
        valid_panel = build_panel(VALID_START, VALID_END)
        gate2 = run_gate(valid_panel, "Gate 2 (validation 2024)")
        overall_supported = gate1["passed"] and gate2["passed"]

    print(f"\n{'='*90}\nOVERALL: {'SUPPORTED' if overall_supported else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="H_NNNNNN_overnight_range_predicts_rth_range_mnq",
        description=(
            "MNQ's own overnight (Globex, non-RTH, 16:00 ET prior day -> "
            "09:30 ET today) realized range predicts the SAME day's own "
            "forward RTH range -- a volatility-forecasting predictor "
            "genuinely incremental over H_AAAAA's own trailing-RTH-range "
            "finding (confirmed via a joint OLS regression during Discovery: "
            "both predictors independently significant, joint R^2=0.381 "
            "exceeding either alone)."
        ),
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive",
            "gate1_passed": gate1["passed"],
            "gate2_passed": (gate2["passed"] if gate2 else None),
        },
        fold_or_split="2020-2023 development block" if not gate1["passed"] else "2020-2023 dev + 2024 validation",
        phase="5",
        n_bets=gate1["n"] + (gate2["n"] if gate2 else 0),
        sharpe_ratio=None,
        return_series=gate1["series"] + (gate2["series"] if gate2 else []),
        return_series_horizon="same_day_rth_range",
    )
    print("\nTrial logged: H_NNNNNN_overnight_range_predicts_rth_range_mnq")


if __name__ == "__main__":
    main()
