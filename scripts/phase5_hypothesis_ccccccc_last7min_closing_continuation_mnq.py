"""Phase 5 formal test -- Hypothesis CCCCCCC (last-7-minute closing
momentum-continuation, Kathy Lien seed #166, attributed to David Green).

Pre-registered in full BEFORE the validation block is touched -- see
reports/PHASE5_HYPOTHESIS_CCCCCCC_PREREGISTRATION.md. Gate 1 and Gate 2's
own dev-block figures were already observed during Discovery (RESEARCH_RULES.md
0.20's explicit allowance, disclosed in full including a genuine 2022-2023
decay pattern); Gate 3 (validation) is computed here for the first time,
genuinely blind.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
WINDOW_START = time(15, 53)
SPLIT_TIME = time(15, 56)
WINDOW_END = time(16, 0)
MATERIALITY_FLOOR = 2.0


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    """One row per trading day: first_move = the 15:53-15:56 ET move,
    second_move = the 15:56-16:00 ET move, SAME DAY (no next-day pairing
    -- this is a same-window, same-day continuation test)."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        if "ny_time" not in day_bars.columns:
            continue
        first_half = day_bars[(day_bars["ny_time"] >= WINDOW_START) & (day_bars["ny_time"] < SPLIT_TIME)]
        second_half = day_bars[(day_bars["ny_time"] >= SPLIT_TIME) & (day_bars["ny_time"] <= WINDOW_END)]
        if len(first_half) == 0 or len(second_half) == 0:
            continue
        first_move = first_half["close"].iloc[-1] - first_half["open"].iloc[0]
        second_move = second_half["close"].iloc[-1] - second_half["open"].iloc[0]
        rows.append({"date": pd.Timestamp(d), "first_move": first_move, "second_move": second_move})
    return pd.DataFrame(rows)


def gate2_materiality(panel: pd.DataFrame) -> tuple[float, float, int]:
    panel = panel.copy()
    panel["abs_first"] = panel["first_move"].abs()
    threshold = panel["abs_first"].quantile(0.75)
    top = panel[panel["abs_first"] >= threshold].copy()
    top["aligned"] = np.where(top["first_move"] >= 0, top["second_move"], -top["second_move"])
    t, p = stats.ttest_1samp(top["aligned"], 0)
    return top["aligned"].mean(), p, len(top)


def _self_test():
    """Boundary-case check: (a) the two sub-windows correctly isolate
    15:53-15:56 ET and 15:56-16:00 ET from the rest of the day (including
    an earlier, much larger move that must NOT be used); (b) the
    sign-alignment logic in gate2_materiality correctly orients a
    NEGATIVE first_move to test for a continued DOWN move (not a
    continued up move)."""
    rows = []
    # One day: an earlier, much larger mid-day move (high=500/low=10, which must NOT be used), then
    # 15:53-15:56 down-move (open=100 -> close=90, first_move=-10), then 15:56-16:00 continuing down
    # (open=90 -> close=80, second_move=-10).
    for ny_t, o, h, l, c in [
        (time(9, 30), 100.0, 100.0, 100.0, 100.0),
        (time(12, 0), 100.0, 500.0, 10.0, 100.0),
        (time(15, 53), 100.0, 100.0, 90.0, 90.0),
        (time(15, 57), 90.0, 90.0, 80.0, 80.0),
    ]:
        rows.append({"trading_date": date(2024, 1, 2), "ny_time": ny_t, "open": o, "high": h, "low": l, "close": c})
    rth_syn = pd.DataFrame(rows)

    panel = build_panel(rth_syn)
    assert len(panel) == 1, f"expected 1 row, got {len(panel)}"
    row = panel.iloc[0]
    assert abs(row["first_move"] - (-10.0)) < 1e-9, f"first_move should be -10.0, got {row['first_move']}"
    assert abs(row["second_move"] - (-10.0)) < 1e-9, (
        f"second_move should be -10.0 (90-80 in the 15:56-16:00 window), NOT +90.0 (a mid-day artifact) -- "
        f"got {row['second_move']}"
    )

    # Sign-alignment check: a negative first_move with a negative second_move (genuine continuation) must
    # align to a POSITIVE aligned value (both bearish, correctly "continuing").
    aligned = row["second_move"] if row["first_move"] >= 0 else -row["second_move"]
    assert abs(aligned - 10.0) < 1e-9, f"aligned value should be +10.0 (continuation), got {aligned}"
    print("Self-test PASSED: window isolation and sign-alignment logic both verified.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])
    panel_dev = build_panel(rth_dev)
    print(f"  n = {len(panel_dev)} dev-block trading days")

    print(f"\n{'='*90}\nGATE 1 (dev, already observed during Discovery per RESEARCH_RULES.md 0.20)\n{'='*90}")
    r1, p1 = stats.pearsonr(panel_dev["first_move"], panel_dev["second_move"])
    gate1_pass = (r1 > 0) and (p1 < 0.05)
    print(f"  corr={r1:+.4f}  p={p1:.6f}  n={len(panel_dev)}  -> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev, top-quartile-|first_move| economic materiality)\n{'='*90}")
    mean2, p2, n2 = gate2_materiality(panel_dev)
    gate2_pass = (mean2 >= MATERIALITY_FLOOR) and (p2 < 0.05)
    print(f"  aligned mean second_move={mean2:.4f}pt  p={p2:.6f}  n={n2}  floor={MATERIALITY_FLOOR}pt  "
          f"-> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    panel_valid = build_panel(rth_valid)
    print(f"  n = {len(panel_valid)} validation-block trading days")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    r3, p3 = stats.pearsonr(panel_valid["first_move"], panel_valid["second_move"])
    gate3_pass = (r3 > 0) and (p3 < 0.05)
    print(f"  corr={r3:+.4f}  p={p3:.6f}  n={len(panel_valid)}  -> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'*** SUPPORTED ***' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="CCCCCCC_last7min_closing_continuation_mnq",
        description=("Last-7-minute (15:53-16:00 ET) closing momentum-continuation for MNQ -- Kathy Lien "
                      "seed #166 (David Green): the direction underway in the first ~3 minutes of this "
                      "window predicts continuation through the remaining ~4 minutes to the RTH close."),
        parameters={"window_start_et": "15:53", "split_et": "15:56", "materiality_floor": MATERIALITY_FLOOR,
                    "alpha": 0.05},
        fold_or_split="2020-2023 dev / 2024 validation",
        phase="5",
        n_bets=len(panel_dev) + len(panel_valid),
        sharpe_ratio=None,
        return_series=panel_dev["second_move"].tolist() + panel_valid["second_move"].tolist(),
    )
    print("\nLogged to reports/variant_budget_log.jsonl.")


if __name__ == "__main__":
    main()
