"""Phase 5 formal test -- Hypothesis BBBBBBB (CBOE Nasdaq-100 Volatility
Index, VXN, level -> the NEXT day's own CLOSING 30-minute (15:30-16:00 ET)
RANGE).

Pre-registered in full BEFORE the validation block is touched for this
specific construction -- see reports/PHASE5_HYPOTHESIS_BBBBBBB_
PREREGISTRATION.md. Gate 1's dev-block figure was already observed during
Discovery (RESEARCH_RULES.md 0.20's explicit allowance); Gate 2 (materiality) and
Gate 3 (validation) are computed here for the first time, genuinely blind.

Mirrors the already-SUPPORTED Hypothesis AAAAAAA's own structure exactly
(RESEARCH_RULES.md 0.11), substituting the closing 30-minute window for the
opening 30-minute window.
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

VXN_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "vxn_daily_full_history.csv"
DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
CLOSE_WINDOW_START = time(15, 30)
MATERIALITY_FLOOR = 2.0


def load_vxn() -> pd.DataFrame:
    df = pd.read_csv(VXN_PATH)
    df["date"] = pd.to_datetime(df["date"])
    return df.rename(columns={"close": "VXNCLS"})


def build_panel(rth: pd.DataFrame, vxn: pd.DataFrame, window_start: date, window_end: date) -> pd.DataFrame:
    """One row per trading day t: VXN close on day t (known at day t's own
    close), paired with day t+1's own CLOSING-30-minute RANGE (high minus
    low, 15:30-16:00 ET) -- the next AVAILABLE RTH trading day, never a
    fixed calendar offset, correctly skipping weekends/holidays."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        if "ny_time" not in day_bars.columns:
            continue
        mask = day_bars["ny_time"] >= CLOSE_WINDOW_START
        if mask.sum() == 0:
            continue
        window = day_bars.loc[mask]
        rows.append({"date": pd.Timestamp(d), "closing_range": window["high"].max() - window["low"].min()})

    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    daily["next_closing_range"] = daily["closing_range"].shift(-1)

    vxn_win = vxn[(vxn["date"] >= pd.Timestamp(window_start) - pd.Timedelta(days=10)) &
                  (vxn["date"] <= pd.Timestamp(window_end))]

    merged = daily.merge(vxn_win, on="date", how="inner")
    return merged.dropna(subset=["next_closing_range", "VXNCLS"])


def gate2_materiality(panel: pd.DataFrame) -> tuple[float, float, int]:
    terciles = pd.qcut(panel["VXNCLS"], 3, labels=["low", "medium", "high"])
    top = panel[terciles == "high"]
    t, p = stats.ttest_1samp(top["next_closing_range"], 0)
    return top["next_closing_range"].mean(), p, len(top)


def _self_test():
    """Boundary-case check: (a) the closing-30-minute window correctly
    isolates the 15:30-16:00 ET high/low from the rest of the day
    (including from an EARLIER, larger move); (b) the next-day pairing
    introduces no lookahead."""
    rows = []
    # Day 1 (2024-01-02): mid-day spikes to high=200/low=50 (a much LARGER
    # mid-day range which the code must NOT use), then a small closing window
    # (15:30-15:59) range of high=110/low=105 (range=5).
    for d, ny_t, o, h, l, c in [
        (date(2024, 1, 2), time(9, 30), 100.0, 101.0, 99.0, 100.5),
        (date(2024, 1, 2), time(12, 0), 100.5, 200.0, 50.0, 108.0),
        (date(2024, 1, 2), time(15, 45), 108.0, 110.0, 105.0, 107.0),
    ]:
        rows.append({"trading_date": d, "ny_time": ny_t, "open": o, "high": h, "low": l, "close": c})
    # Day 2 (2024-01-03): closing window high=70/low=60 (range=10) -- this is the TARGET for day 1's VXN.
    for d, ny_t, o, h, l, c in [
        (date(2024, 1, 3), time(9, 30), 65.0, 66.0, 64.0, 65.5),
        (date(2024, 1, 3), time(12, 0), 65.5, 90.0, 40.0, 68.0),
        (date(2024, 1, 3), time(15, 45), 68.0, 70.0, 60.0, 62.0),
    ]:
        rows.append({"trading_date": d, "ny_time": ny_t, "open": o, "high": h, "low": l, "close": c})
    rth_syn = pd.DataFrame(rows)

    vxn_syn = pd.DataFrame({"date": pd.to_datetime([date(2024, 1, 2), date(2024, 1, 3)]), "VXNCLS": [25.0, 30.0]})

    panel = build_panel(rth_syn, vxn_syn, date(2024, 1, 1), date(2024, 1, 3))
    assert len(panel) == 1, f"expected 1 row (day 1's own VXN pairs with day 2's closing range), got {len(panel)}"
    row = panel.iloc[0]
    assert row["date"] == pd.Timestamp(date(2024, 1, 2)), f"wrong date: {row['date']}"
    assert abs(row["VXNCLS"] - 25.0) < 1e-9, f"VXNCLS should be 25.0 (day1's own), got {row['VXNCLS']}"
    assert abs(row["next_closing_range"] - 10.0) < 1e-9, (
        f"next_closing_range should be 10.0 (day2's own 70-60 closing window), NOT 5.0 (day1's own closing "
        f"window) and NOT 50.0 (day2's own mid-day 90-40 range) -- got {row['next_closing_range']}"
    )
    print("Self-test PASSED: closing-window isolation and no-lookahead next-day pairing both verified.")


def main():
    _self_test()

    vxn = load_vxn()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])
    panel_dev = build_panel(rth_dev, vxn, DEV_START, DEV_END)
    print(f"  n = {len(panel_dev)} dev-block trading days")

    print(f"\n{'='*90}\nGATE 1 (dev, already observed during Discovery per RESEARCH_RULES.md 0.20)\n{'='*90}")
    r1, p1 = stats.pearsonr(panel_dev["VXNCLS"], panel_dev["next_closing_range"])
    gate1_pass = (r1 > 0) and (p1 < 0.05)
    print(f"  corr={r1:+.4f}  p={p1:.6f}  n={len(panel_dev)}  -> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev, top-tercile-VXN economic materiality, computed fresh)\n{'='*90}")
    mean2, p2, n2 = gate2_materiality(panel_dev)
    gate2_pass = (mean2 >= MATERIALITY_FLOOR) and (p2 < 0.05)
    print(f"  mean closing range (top-VXN-tercile)={mean2:.4f}pt  p={p2:.6f}  n={n2}  floor={MATERIALITY_FLOOR}pt  "
          f"-> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    panel_valid = build_panel(rth_valid, vxn, VALID_START, VALID_END)
    print(f"  n = {len(panel_valid)} validation-block trading days")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    r3, p3 = stats.pearsonr(panel_valid["VXNCLS"], panel_valid["next_closing_range"])
    gate3_pass = (r3 > 0) and (p3 < 0.05)
    print(f"  corr={r3:+.4f}  p={p3:.6f}  n={len(panel_valid)}  -> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'*** SUPPORTED ***' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="BBBBBBB_vxn_closing_range_mnq",
        description=("CBOE Nasdaq-100 Volatility Index (VXN) level vs. the NEXT day's own closing "
                      "30-minute (15:30-16:00 ET) RANGE -- the mirror-opposite target from the already-"
                      "SUPPORTED Hypothesis AAAAAAA (opening 30-minute range)."),
        parameters={"close_window_start_et": "15:30", "materiality_floor": MATERIALITY_FLOOR, "alpha": 0.05},
        fold_or_split="2020-2023 dev / 2024 validation",
        phase="5",
        n_bets=len(panel_dev) + len(panel_valid),
        sharpe_ratio=None,
        return_series=panel_dev["next_closing_range"].tolist() + panel_valid["next_closing_range"].tolist(),
    )
    print("\nLogged to reports/variant_budget_log.jsonl.")


if __name__ == "__main__":
    main()
