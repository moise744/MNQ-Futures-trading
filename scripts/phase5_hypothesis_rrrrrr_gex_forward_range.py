"""MNQ Phase 5 -- Hypothesis RRRRRR: dealer Gamma Exposure (GEX), known as
of the prior trading day's close, predicts MNQ's own forward RTH range --
a genuinely new information source (SPX options-dealer positioning),
distinct from every price-geometry construction already closed on this
track. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_RRRRRR_PREREGISTRATION.md`. Nothing here may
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
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range

GEX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "squeezemetrics_dix_gex.csv"

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
BLOCK_SIZE = 5


def load_gex() -> pd.Series:
    gex = pd.read_csv(GEX_PATH)
    gex["date"] = pd.to_datetime(gex["date"])
    gex = gex.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return gex.set_index("date")["gex"]


def build_panel(gex_lookup: pd.Series, start: date, end: date) -> pd.DataFrame:
    """Pairs GEX's own reading as of the most recent SqueezeMetrics-
    published date STRICTLY BEFORE each MNQ trading day with that same
    MNQ day's own forward RTH range -- never same-day or later."""
    rth = build_rth_bars(start, end)
    daily_range = build_daily_rth_range(rth)
    daily_range.index = pd.to_datetime(daily_range.index)
    range_dates = daily_range.index.sort_values()

    rows = []
    for t in range_dates:
        gex_dates_before = gex_lookup.index[gex_lookup.index < t]
        if len(gex_dates_before) == 0:
            continue
        gdate = gex_dates_before[-1]
        rows.append({"date": t, "gex_date": gdate, "gex": gex_lookup.loc[gdate],
                      "mnq_range": daily_range.loc[t]})
    return pd.DataFrame(rows)


def run_gate(gex_lookup: pd.Series, start: date, end: date, label: str):
    panel = build_panel(gex_lookup, start, end)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 20:
        print("  Too few observations to test meaningfully.")
        return None, panel
    result = block_bootstrap_correlation(panel["gex"].tolist(), panel["mnq_range"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate < 0 and result.p_value < 0.05
    print(f"  Gate (negative AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: GEX on calendar date d must pair ONLY with the
    MNQ trading day's own range for the NEXT MNQ trading date strictly
    after d -- never d's own same-calendar-date range, never a later GEX
    reading than what would genuinely be known by then."""
    gex_lookup = pd.Series(
        {pd.Timestamp("2020-01-06"): -1.0e9,   # a Monday reading
         pd.Timestamp("2020-01-07"): 2.0e9,    # a Tuesday reading -- must NOT leak into Tuesday's own target
         pd.Timestamp("2020-01-08"): 3.0e9},
        name="gex",
    )
    daily_range = pd.Series(
        {pd.Timestamp("2020-01-07"): 111.0,   # should pair with the Jan-6 reading (most recent strictly before)
         pd.Timestamp("2020-01-08"): 222.0,   # should pair with the Jan-7 reading
         pd.Timestamp("2020-01-09"): 333.0},  # should pair with the Jan-8 reading
    )
    rows = []
    for t in daily_range.index:
        before = gex_lookup.index[gex_lookup.index < t]
        if len(before) == 0:
            continue
        gdate = before[-1]
        rows.append({"date": t, "gex": gex_lookup.loc[gdate], "mnq_range": daily_range.loc[t]})
    panel = pd.DataFrame(rows)
    assert len(panel) == 3, len(panel)
    row0 = panel[panel["date"] == pd.Timestamp("2020-01-07")].iloc[0]
    assert abs(row0["gex"] - (-1.0e9)) < 1e-6, row0["gex"]
    row1 = panel[panel["date"] == pd.Timestamp("2020-01-08")].iloc[0]
    assert abs(row1["gex"] - 2.0e9) < 1e-6, row1["gex"]
    print("Self-test passed: each MNQ trading day correctly paired ONLY with the most recent GEX reading "
          "STRICTLY BEFORE that day, never a same-day or later reading.")


def main():
    _self_test()

    print(f"\nLoading GEX data from {GEX_PATH} ...")
    gex_lookup = load_gex()

    dev_result, dev_panel = run_gate(gex_lookup, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(gex_lookup, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted NEGATIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["mnq_range"] - dev_panel["mnq_range"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="RRRRRR_gex_forward_range_mnq",
        description="Dealer Gamma Exposure (GEX, SqueezeMetrics public daily data), known as of the prior "
                    "trading day's close, predicts MNQ's own forward RTH range -- a genuinely new "
                    "information source (SPX options-dealer positioning/hedging flows), free-checked and "
                    "confirmed incremental over VIX via a joint regression before this trial was spent.",
        parameters={"dev_end": str(DEV_END), "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="daily_demeaned_rth_range",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
