"""Phase 5 formal test -- Hypothesis ZZZZZZ (CBOE SKEW change -> first
30 minutes of the NEXT RTH session, not the whole next day).

Pre-registered in full BEFORE this script examines the validation block --
see reports/PHASE5_HYPOTHESIS_ZZZZZZ_PREREGISTRATION.md. Gate 1's dev-block
figure was already observed during Discovery (RESEARCH_RULES.md 0.20's explicit
allowance, disclosed in full in the pre-registration's own exploratory
multi-split table); Gate 2 (materiality) and Gate 3 (validation) are
computed here for the first time, on the frozen construction.

Construction reuses LLLLLL's own already-verified load_daily_skew
(RESEARCH_RULES.md 0.11); the windowed-target logic is new but structurally
mirrors LLLLLL's own build_panel exactly, substituting a 09:30-10:00 ET
sub-window target for LLLLLL's own full-day target.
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
from scripts.skew_index_mnq_directional_evidence_gathering import load_daily_skew, _sanity_check

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
SPLIT_TIME = time(10, 0)
MATERIALITY_FLOOR = 2.0


def build_windowed_panel(rth: pd.DataFrame, skew: pd.DataFrame, split_time: time) -> pd.DataFrame:
    """For each RTH day, computes the 09:30-split_time open-to-close
    sub-move; pairs day t's own SKEW-change (known at day t's close, per
    LLLLLL's own already-verified convention) with day t+1's own
    FIRST-WINDOW move -- never the whole day."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        if "ny_time" not in day_bars.columns or len(day_bars) == 0:
            continue
        open_price = day_bars.iloc[0]["open"]
        mask = day_bars["ny_time"] <= split_time
        if mask.sum() == 0:
            continue
        split_price = day_bars.loc[mask, "close"].iloc[-1]
        rows.append({"date": pd.Timestamp(d), "first_window_move": split_price - open_price})

    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    daily["next_first_window_move"] = daily["first_window_move"].shift(-1)

    skew = skew.copy().sort_values("date").reset_index(drop=True)
    skew["date"] = pd.to_datetime(skew["date"])
    skew["skew_change"] = skew["skew_close"].diff()

    merged = daily.merge(skew, on="date", how="inner")
    return merged.dropna(subset=["next_first_window_move", "skew_change"])


def gate2_materiality(panel: pd.DataFrame) -> tuple[float, float, int]:
    panel = panel.copy()
    panel["abs_change"] = panel["skew_change"].abs()
    terciles = pd.qcut(panel["abs_change"], 3, labels=["small", "medium", "large"])
    top = panel[terciles == "large"]
    aligned = np.sign(top["skew_change"]) * top["next_first_window_move"]
    t, p = stats.ttest_1samp(aligned, 0)
    return aligned.mean(), p, len(top)


def _self_test():
    """Boundary-case check: (a) the split-time window correctly isolates
    the 09:30-SPLIT sub-move from the full day, distinct from a later
    bar's own close; (b) the pairing introduces no lookahead -- SKEW's
    own change REALIZED AS OF day t's close (skew_close[t]-skew_close[t-1],
    LLLLLL's own already-verified convention) must pair with day t+1's own
    window move, never day t's own or a later day's."""
    # Two MNQ RTH days: day1 (2024-01-02), day2 (2024-01-03).
    # Day 1: open=100, 09:30-10:00 close=103 (first-window move=+3), later drifts to 110
    #        (a full-day move of +10 -- if the code wrongly used the full day, the assertion below fails).
    # Day 2: open=110, 09:30-10:00 close=108 (first-window move=-2), later drifts to 120.
    rows = []
    for d, o, t_close, later_close, ny_t in [
        (date(2024, 1, 2), 100.0, 103.0, 110.0, time(9, 45)),
        (date(2024, 1, 3), 110.0, 108.0, 120.0, time(9, 45)),
    ]:
        rows.append({"trading_date": d, "ny_time": time(9, 30), "open": o, "high": o, "low": o, "close": o})
        rows.append({"trading_date": d, "ny_time": ny_t, "open": o, "high": t_close, "low": o, "close": t_close})
        rows.append({"trading_date": d, "ny_time": time(15, 59), "open": t_close, "high": later_close,
                      "low": t_close, "close": later_close})
    rth_syn = pd.DataFrame(rows)

    # THREE SKEW dates are needed: day0 provides the baseline so day1's own skew_change (realized as of
    # day1's close) is defined; day1 and day2 give day1's own change a distinguishable, checkable value.
    skew_syn = pd.DataFrame({
        "date": [date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3)],
        "skew_close": [100.0, 130.0, 999.0],  # day2's own value is irrelevant to this specific pairing check
    })

    panel = build_windowed_panel(rth_syn, skew_syn, SPLIT_TIME)
    assert len(panel) == 1, (
        f"expected exactly 1 valid row (day1's own skew_change paired with day2's own window move; "
        f"day2's own skew_change has no day3 to pair with, so it must be dropped) -- got {len(panel)}"
    )
    row = panel.iloc[0]
    # Day 1's own SKEW change (130-100=30, realized as of day1's close) must pair with Day 2's own
    # FIRST-WINDOW move (108-110=-2), not Day 2's own full-day move (120-110=+10).
    assert row["date"] == pd.Timestamp(date(2024, 1, 2)), f"wrong date paired: {row['date']}"
    assert abs(row["skew_change"] - 30.0) < 1e-9, f"skew_change should be 30.0 (130-100), got {row['skew_change']}"
    assert abs(row["next_first_window_move"] - (-2.0)) < 1e-9, (
        f"next_first_window_move should be -2.0 (108-110), NOT +10.0 (the full-day move) -- got "
        f"{row['next_first_window_move']}"
    )
    print("Self-test PASSED: window isolation and no-lookahead next-day pairing both verified.")


def main():
    _self_test()

    skew = load_daily_skew()
    _sanity_check(skew)

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])
    panel_dev = build_windowed_panel(rth_dev, skew, SPLIT_TIME)
    print(f"  n = {len(panel_dev)} dev-block trading days")

    print(f"\n{'='*90}\nGATE 1 (dev, already observed during Discovery per RESEARCH_RULES.md 0.20)\n{'='*90}")
    r1, p1 = stats.pearsonr(panel_dev["skew_change"], panel_dev["next_first_window_move"])
    gate1_pass = (r1 > 0) and (p1 < 0.05)
    print(f"  corr={r1:+.4f}  p={p1:.4f}  n={len(panel_dev)}  -> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev, top-tercile-|skew_change| economic materiality, computed fresh)\n{'='*90}")
    mean2, p2, n2 = gate2_materiality(panel_dev)
    gate2_pass = (mean2 >= MATERIALITY_FLOOR) and (p2 < 0.05)
    print(f"  mean aligned first-window move={mean2:+.4f}pt  p={p2:.4f}  n={n2}  floor={MATERIALITY_FLOOR}pt  "
          f"-> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    panel_valid = build_windowed_panel(rth_valid, skew, SPLIT_TIME)
    print(f"  n = {len(panel_valid)} validation-block trading days")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    r3, p3 = stats.pearsonr(panel_valid["skew_change"], panel_valid["next_first_window_move"])
    gate3_pass = (r3 > 0) and (p3 < 0.05)
    print(f"  corr={r3:+.4f}  p={p3:.4f}  n={len(panel_valid)}  -> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'*** SUPPORTED ***' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="ZZZZZZ_skew_change_first30min_mnq",
        description=("CBOE SKEW day-over-day change vs. the first 30 minutes (09:30-10:00 ET) of the NEXT "
                      "RTH session -- tests whether LLLLLL's own already-observed full-day near-miss "
                      "concentrates in a scalp-shaped opening window."),
        parameters={"split_time_et": "10:00", "materiality_floor": MATERIALITY_FLOOR, "alpha": 0.05},
        fold_or_split="2020-2023 dev / 2024 validation",
        phase="5",
        n_bets=len(panel_dev) + len(panel_valid),
        sharpe_ratio=None,
        return_series=panel_dev["next_first_window_move"].tolist() + panel_valid["next_first_window_move"].tolist(),
    )
    print("\nLogged to reports/variant_budget_log.jsonl.")


if __name__ == "__main__":
    main()
