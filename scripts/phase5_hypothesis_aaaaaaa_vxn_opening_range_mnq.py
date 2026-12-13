"""Phase 5 formal test -- Hypothesis AAAAAAA (CBOE Nasdaq-100 Volatility
Index, VXN, level -> the NEXT day's own opening 30-minute (09:30-10:00 ET)
RANGE).

Pre-registered in full BEFORE the validation block is touched for this
specific construction -- see reports/PHASE5_HYPOTHESIS_AAAAAAA_
PREREGISTRATION.md. Gate 1's dev-block figure was already observed during
Discovery (RESEARCH_RULES.md 0.20's explicit allowance); Gate 2 (materiality) and
Gate 3 (validation) are computed here for the first time, genuinely blind.

A RELATED but explicitly DIFFERENT construction (VXN level vs. the full
RTH range, not the opening-30-minute range) was examined on BOTH blocks
together during Discovery and is recorded as an unconfirmable finding,
NOT tested here -- see VXN_FULLRANGE_DISCOVERY_UNCONFIRMABLE_DISCLOSURE.md.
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
SPLIT_TIME = time(10, 0)
MATERIALITY_FLOOR = 2.0


def load_vxn() -> pd.DataFrame:
    df = pd.read_csv(VXN_PATH)
    df["date"] = pd.to_datetime(df["date"])
    return df.rename(columns={"close": "VXNCLS"})


def build_panel(rth: pd.DataFrame, vxn: pd.DataFrame, window_start: date, window_end: date) -> pd.DataFrame:
    """One row per trading day t: VXN close on day t (known at day t's own
    close), paired with day t+1's own opening-30-minute RANGE (high minus
    low, 09:30-SPLIT_TIME ET) -- the next AVAILABLE RTH trading day, never
    a fixed calendar offset, correctly skipping weekends/holidays."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        if "ny_time" not in day_bars.columns:
            continue
        mask = day_bars["ny_time"] <= SPLIT_TIME
        if mask.sum() == 0:
            continue
        window = day_bars.loc[mask]
        rows.append({"date": pd.Timestamp(d), "opening_range": window["high"].max() - window["low"].min()})

    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    daily["next_opening_range"] = daily["opening_range"].shift(-1)

    vxn_win = vxn[(vxn["date"] >= pd.Timestamp(window_start) - pd.Timedelta(days=10)) &
                  (vxn["date"] <= pd.Timestamp(window_end))]

    merged = daily.merge(vxn_win, on="date", how="inner")
    return merged.dropna(subset=["next_opening_range", "VXNCLS"])


def gate2_materiality(panel: pd.DataFrame) -> tuple[float, float, int]:
    terciles = pd.qcut(panel["VXNCLS"], 3, labels=["low", "medium", "high"])
    top = panel[terciles == "high"]
    t, p = stats.ttest_1samp(top["next_opening_range"], 0)
    return top["next_opening_range"].mean(), p, len(top)


def _self_test():
    """Boundary-case check: (a) the opening-30-minute window correctly
    isolates the 09:30-10:00 ET high/low from the full day's own range;
    (b) the next-day pairing introduces no lookahead -- VXN known at day
    t's close must pair with day t+1's own opening range, never day t's
    own or a later day's."""
    rows = []
    # Day 1 (2024-01-02): opening window (09:30-09:45) high=105/low=99 (range=6),
    #                     later bars spike to high=130/low=90 (a much LARGER full-day range of 40,
    #                     which the code must NOT use).
    for d, ny_t, o, h, l, c in [
        (date(2024, 1, 2), time(9, 30), 100.0, 101.0, 99.0, 100.5),
        (date(2024, 1, 2), time(9, 45), 100.5, 105.0, 99.0, 102.0),
        (date(2024, 1, 2), time(15, 59), 102.0, 130.0, 90.0, 110.0),
    ]:
        rows.append({"trading_date": d, "ny_time": ny_t, "open": o, "high": h, "low": l, "close": c})
    # Day 2 (2024-01-03): opening window high=50/low=40 (range=10) -- this is the TARGET for day 1's VXN.
    for d, ny_t, o, h, l, c in [
        (date(2024, 1, 3), time(9, 30), 45.0, 46.0, 44.0, 45.5),
        (date(2024, 1, 3), time(9, 45), 45.5, 50.0, 40.0, 47.0),
        (date(2024, 1, 3), time(15, 59), 47.0, 60.0, 30.0, 55.0),
    ]:
        rows.append({"trading_date": d, "ny_time": ny_t, "open": o, "high": h, "low": l, "close": c})
    rth_syn = pd.DataFrame(rows)

    vxn_syn = pd.DataFrame({"date": pd.to_datetime([date(2024, 1, 2), date(2024, 1, 3)]), "VXNCLS": [25.0, 30.0]})

    panel = build_panel(rth_syn, vxn_syn, date(2024, 1, 1), date(2024, 1, 3))
    assert len(panel) == 1, f"expected 1 row (day 1's own VXN pairs with day 2's opening range), got {len(panel)}"
    row = panel.iloc[0]
    assert row["date"] == pd.Timestamp(date(2024, 1, 2)), f"wrong date: {row['date']}"
    assert abs(row["VXNCLS"] - 25.0) < 1e-9, f"VXNCLS should be 25.0 (day1's own), got {row['VXNCLS']}"
    assert abs(row["next_opening_range"] - 10.0) < 1e-9, (
        f"next_opening_range should be 10.0 (day2's own 50-40 opening window), NOT 6.0 (day1's own opening "
        f"window) and NOT 40.0 (day1's own full-day range) -- got {row['next_opening_range']}"
    )
    print("Self-test PASSED: opening-window isolation and no-lookahead next-day pairing both verified.")


def main():
    _self_test()

    vxn = load_vxn()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])
    panel_dev = build_panel(rth_dev, vxn, DEV_START, DEV_END)
    print(f"  n = {len(panel_dev)} dev-block trading days")

    print(f"\n{'='*90}\nGATE 1 (dev, already observed during Discovery per RESEARCH_RULES.md 0.20)\n{'='*90}")
    r1, p1 = stats.pearsonr(panel_dev["VXNCLS"], panel_dev["next_opening_range"])
    gate1_pass = (r1 > 0) and (p1 < 0.05)
    print(f"  corr={r1:+.4f}  p={p1:.6f}  n={len(panel_dev)}  -> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev, top-tercile-VXN economic materiality, computed fresh)\n{'='*90}")
    mean2, p2, n2 = gate2_materiality(panel_dev)
    gate2_pass = (mean2 >= MATERIALITY_FLOOR) and (p2 < 0.05)
    print(f"  mean opening range (top-VXN-tercile)={mean2:.4f}pt  p={p2:.6f}  n={n2}  floor={MATERIALITY_FLOOR}pt  "
          f"-> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    panel_valid = build_panel(rth_valid, vxn, VALID_START, VALID_END)
    print(f"  n = {len(panel_valid)} validation-block trading days")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    r3, p3 = stats.pearsonr(panel_valid["VXNCLS"], panel_valid["next_opening_range"])
    gate3_pass = (r3 > 0) and (p3 < 0.05)
    print(f"  corr={r3:+.4f}  p={p3:.6f}  n={len(panel_valid)}  -> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'*** SUPPORTED ***' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="AAAAAAA_vxn_opening_range_mnq",
        description=("CBOE Nasdaq-100 Volatility Index (VXN) level vs. the NEXT day's own opening "
                      "30-minute (09:30-10:00 ET) RANGE -- genuinely distinct target from the already-"
                      "SUPPORTED VIX-vs-full-RTH-range Hypothesis XXXX, and from a disclosed, currently-"
                      "unconfirmable VXN-vs-full-RTH-range Discovery finding."),
        parameters={"split_time_et": "10:00", "materiality_floor": MATERIALITY_FLOOR, "alpha": 0.05},
        fold_or_split="2020-2023 dev / 2024 validation",
        phase="5",
        n_bets=len(panel_dev) + len(panel_valid),
        sharpe_ratio=None,
        return_series=panel_dev["next_opening_range"].tolist() + panel_valid["next_opening_range"].tolist(),
    )
    print("\nLogged to reports/variant_budget_log.jsonl.")


if __name__ == "__main__":
    main()
