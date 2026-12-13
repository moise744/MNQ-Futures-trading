"""Phase 5 -- Hypothesis FFFFFFF: "Turnaround Tuesday" (Tuesday-morning
selloff, afternoon rebound). Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_FFFFFFF_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
SPLIT_TIME = time(11, 0)
MATERIALITY_FLOOR = 2.0
TUESDAY = 1  # Monday=0 convention


def build_turnaround_tuesday_series(rth: pd.DataFrame) -> pd.DataFrame:
    """One row per qualifying Tuesday (morning decline by 11:00 ET):
    afternoon_return = RTH close - price at 11:00 ET."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if pd.Timestamp(d).dayofweek != TUESDAY:
            continue
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        morning_mask = day_bars["ny_time"] <= SPLIT_TIME
        if morning_mask.sum() == 0 or morning_mask.sum() == len(day_bars):
            continue
        rth_open = day_bars["open"].iloc[0]
        price_at_1100 = day_bars.loc[morning_mask, "close"].iloc[-1]
        rth_close = day_bars["close"].iloc[-1]
        morning_return = price_at_1100 - rth_open
        if morning_return >= 0:
            continue  # only qualifying (declining) Tuesday mornings
        rows.append({
            "date": d, "rth_open": rth_open, "price_at_1100": price_at_1100, "rth_close": rth_close,
            "morning_return": morning_return, "afternoon_return": rth_close - price_at_1100,
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def _self_test():
    """Boundary-case check: (a) only Tuesdays are considered; (b) only
    mornings that DECLINE by 11:00 ET qualify; (c) afternoon_return is
    computed from the 11:00 ET price to the RTH close, never the open."""
    rows = []
    # Monday 2024-01-01: would qualify on every other criterion but must be excluded (wrong weekday).
    for ny_t, o, c in [(time(9, 30), 100.0, 100.0), (time(11, 0), 100.0, 95.0), (time(15, 59), 95.0, 110.0)]:
        rows.append({"trading_date": date(2024, 1, 1), "ny_time": ny_t, "open": o, "high": c, "low": c, "close": c})
    # Tuesday 2024-01-02: a genuine qualifying decline (100 -> 90 by 11:00), then a rebound to 105 by close.
    for ny_t, o, c in [(time(9, 30), 100.0, 100.0), (time(11, 0), 100.0, 90.0), (time(15, 59), 90.0, 105.0)]:
        rows.append({"trading_date": date(2024, 1, 2), "ny_time": ny_t, "open": o, "high": c, "low": c, "close": c})
    # Tuesday 2024-01-09: morning RISES (100 -> 103 by 11:00) -- must be excluded (non-qualifying condition).
    for ny_t, o, c in [(time(9, 30), 100.0, 100.0), (time(11, 0), 100.0, 103.0), (time(15, 59), 103.0, 108.0)]:
        rows.append({"trading_date": date(2024, 1, 9), "ny_time": ny_t, "open": o, "high": c, "low": c, "close": c})
    rth_syn = pd.DataFrame(rows)

    panel = build_turnaround_tuesday_series(rth_syn)
    assert len(panel) == 1, f"expected exactly 1 qualifying Tuesday, got {len(panel)}: {panel}"
    row = panel.iloc[0]
    assert row["date"] == date(2024, 1, 2), row["date"]
    assert abs(row["morning_return"] - (-10.0)) < 1e-9, row["morning_return"]
    assert abs(row["afternoon_return"] - 15.0) < 1e-9, row["afternoon_return"]  # 105 - 90 = 15, NOT 105-100
    print("Self-test PASSED: weekday filter, decline condition, and 11:00-to-close return all verified.")


def run_gate(start: date, end: date, label: str):
    rth = build_rth_bars(start, end)
    panel = build_turnaround_tuesday_series(rth)
    result = block_bootstrap_mean(panel["afternoon_return"].tolist(), block_size=1, n_bootstrap=3000, seed=0)
    gate_pass = (result.point_estimate >= MATERIALITY_FLOOR) and (result.p_value < 0.05)
    print(f"\n--- {label} ---")
    print(f"  n = {len(panel)} qualifying Tuesdays")
    print(f"  mean afternoon_return = {result.point_estimate:+.4f}pt  p={result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    print(f"  Gate (mean>={MATERIALITY_FLOOR}pt AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return panel, result, gate_pass


def main():
    _self_test()

    print(f"\n{'='*90}\nGATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})\n{'='*90}")
    dev_panel, dev_result, gate1_pass = run_gate(DEV_START, DEV_END, "Gate 1 (dev)")

    valid_panel, valid_result, gate2_pass = None, None, False
    if gate1_pass:
        print(f"\n{'='*90}\nGATE 2 -- VALIDATION BLOCK ({VALID_START} to {VALID_END}, genuinely blind)\n{'='*90}")
        valid_panel, valid_result, gate2_pass = run_gate(VALID_START, VALID_END, "Gate 2 (validation)")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    overall = gate1_pass and gate2_pass
    print(f"\n{'='*90}\nDECISION: FFFFFFF {'SUPPORTED' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    return_series = dev_panel["afternoon_return"].tolist()
    n_bets = len(dev_panel)
    if valid_panel is not None:
        return_series += valid_panel["afternoon_return"].tolist()
        n_bets += len(valid_panel)

    trial = log_trial(
        hypothesis_id="FFFFFFF_turnaround_tuesday_mnq",
        description=(
            "\"Turnaround Tuesday\" -- Kathy Lien Research Foundation corpus seed #85 (Boris Schlossberg): "
            "a Tuesday-morning (09:30-11:00 ET) price decline predicts an afternoon (11:00 ET to RTH close) "
            "rebound. Genuinely novel construction for MNQ -- distinct from Monday-RTH, Hypothesis JJJJJJ "
            "(late-session trend confirmation), and Hypothesis KKKKKK (opening gap continuation)."
        ),
        parameters={
            "split_time_et": "11:00", "materiality_floor": MATERIALITY_FLOOR, "alpha": 0.05,
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=return_series,
        return_series_horizon="same_day_1100_to_close",
    )
    print(f"\nLogged as trial_id={trial.trial_id} to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
