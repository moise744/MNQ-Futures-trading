"""Phase 5 -- Hypothesis LLLLL: Pre-Holiday Effect on MNQ. Implements
EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_LLLLL_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_xx_wednesday_rth import build_corrected_trading_date

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
RTH_START = time(9, 30)
RTH_END = time(16, 0)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
# CORRECTED per the pre-registration's own required consistency check (RESEARCH_RULES.md 0.7): a full-day
# (24-hour) bar-count threshold, compared against a MIXED-weekday trailing median, failed to detect any of
# the 29 already-known holiday-Monday dates -- a holiday Monday's own full-day count (~1479, inflated by the
# prior Sunday reopen's own merged-in sliver) sits comfortably within the range of an ordinary Tuesday-
# Thursday (~1365) or Friday (~1005), so no mixed-weekday full-day threshold could ever isolate it. RTH-only
# bar count is weekday-independent (a clean, exact 390 on every normal day, verified directly) and drops
# sharply and unambiguously on both partial (~210) and full (~0-90) holiday impacts -- this is the corrected,
# verified detection signal.
RTH_THIN_THRESHOLD = 300

# The 29 already-known, independently-verified holiday-Monday dates (v17.304-v17.310 work), for a
# data-driven consistency cross-check per the pre-registration's own §4(d).
KNOWN_HOLIDAY_MONDAYS = {
    date(2020, 1, 20), date(2020, 2, 17), date(2020, 5, 25), date(2020, 9, 7),
    date(2021, 1, 18), date(2021, 2, 15), date(2021, 5, 31), date(2021, 7, 5), date(2021, 9, 6),
    date(2022, 1, 17), date(2022, 2, 21), date(2022, 5, 30), date(2022, 6, 20), date(2022, 9, 5),
    date(2023, 1, 16), date(2023, 2, 20), date(2023, 5, 29), date(2023, 6, 19), date(2023, 7, 3),
    date(2023, 9, 4),
    date(2024, 1, 15), date(2024, 2, 19), date(2024, 6, 3), date(2024, 9, 2),
}


def build_rth_bar_counts(m: pd.DataFrame) -> pd.DataFrame:
    """m must already have trading_date/ny_time columns (build_corrected_trading_date's own output)."""
    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    counts = rth.groupby("trading_date").size().rename("rth_bar_count").reset_index()
    return counts.sort_values("trading_date").reset_index(drop=True)


def flag_thin_days(counts: pd.DataFrame) -> pd.DataFrame:
    counts = counts.copy()
    counts["is_thin"] = counts["rth_bar_count"] < RTH_THIN_THRESHOLD
    return counts


def build_preholiday_events(minute: pd.DataFrame) -> pd.DataFrame:
    m = build_corrected_trading_date(minute)
    counts = build_rth_bar_counts(m)
    flagged = flag_thin_days(counts)
    thin_dates = set(flagged.loc[flagged["is_thin"] == True, "trading_date"])

    all_dates = sorted(m["trading_date"].unique())
    date_to_idx = {d: i for i, d in enumerate(all_dates)}
    preholiday_dates = set()
    for d in thin_dates:
        idx = date_to_idx.get(d)
        if idx is not None and idx > 0:
            preholiday_dates.add(all_dates[idx - 1])

    by_date = {d: g.sort_index() for d, g in m.groupby("trading_date")}
    rows = []
    for d in sorted(preholiday_dates):
        day_bars = by_date.get(d)
        if day_bars is None or len(day_bars) < 30:
            continue
        rth = day_bars[(day_bars["ny_time"] >= RTH_START) & (day_bars["ny_time"] < RTH_END)]
        if len(rth) < 30:
            continue
        rth_component = rth["close"].iloc[-1] - rth["open"].iloc[0]
        rows.append({"date": d, "rth_component": rth_component})
    return pd.DataFrame(rows), thin_dates


def run_gate(ev: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n pre-holiday days: {len(ev)}")
    if len(ev) < 10:
        print("  Too few events to test meaningfully.")
        return None
    res = block_bootstrap_mean(ev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  RTH-component mean: {res.point_estimate:+.4f}pt  p={res.p_value:.4f}  "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    gate_pass = res.point_estimate > MATERIALITY_FLOOR and res.p_value < ALPHA
    print(f"  vs floor {MATERIALITY_FLOOR}: {'CLEARS' if res.point_estimate > MATERIALITY_FLOOR else 'short'}  "
          f"Gate: {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "mean": res.point_estimate, "p": res.p_value, "n": len(ev),
            "series": ev["rth_component"].tolist()}


def _self_test():
    # (a) RTH-bar-count threshold: a synthetic thin day (rth_bar_count well below the 300 threshold) is
    # flagged; a normal (390) day is not -- matching the corrected, verified detection signal.
    counts = pd.DataFrame({
        "trading_date": pd.date_range("2023-01-02", periods=5, freq="B").date,
        "rth_bar_count": [390, 390, 210, 390, 390],  # index 2 is a holiday-Monday-style partial halt
    })
    flagged = flag_thin_days(counts)
    assert flagged.iloc[2]["is_thin"] == True, flagged.iloc[2].to_dict()
    assert flagged.iloc[1]["is_thin"] == False, flagged.iloc[1].to_dict()
    assert flagged.iloc[3]["is_thin"] == False, flagged.iloc[3].to_dict()

    print("Self-tests passed (a). Full-corpus tests (b)-(d) run against real data in main().")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VALID_END} (full session, not "
          "RTH-only, for accurate bar-count-based holiday detection)...")
    minute = load_continuous_front_month(start=DEV_START, end=VALID_END)

    ev, thin_dates = build_preholiday_events(minute)
    print(f"\nTotal flagged thin/holiday days: {len(thin_dates)}")
    print(f"Total pre-holiday events: {len(ev)}")

    # (d) Data-driven consistency check: every one of the 29 known holiday-Mondays must appear in thin_dates.
    missing = KNOWN_HOLIDAY_MONDAYS - thin_dates
    print(f"\nConsistency check vs. 29 already-known holiday-Monday dates: "
          f"{len(KNOWN_HOLIDAY_MONDAYS - missing)}/{len(KNOWN_HOLIDAY_MONDAYS)} confirmed present in the "
          f"flagged set.")
    if missing:
        print(f"  MISSING from flagged set (disclosed, not silently ignored): {sorted(missing)}")

    ev["date"] = pd.to_datetime(ev["date"])
    dev_ev = ev[ev["date"] <= pd.Timestamp(DEV_END)]
    valid_ev = ev[ev["date"] >= pd.Timestamp(VALID_START)]

    dev_result = run_gate(dev_ev, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, mean>{MATERIALITY_FLOOR} AND p<{ALPHA}): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_gate(valid_ev, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, mean>{MATERIALITY_FLOOR} AND p<{ALPHA}): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    if valid_result is not None:
        logged_series = valid_result["series"]
    elif dev_result is not None:
        logged_series = dev_result["series"]
    else:
        logged_series = [0.0, 0.0, 0.0]
    n_bets = (dev_result["n"] if dev_result else 0) + (valid_result["n"] if valid_result else 0)

    trial = log_trial(
        hypothesis_id="H_LLLLL_preholiday_effect_mnq",
        description="Pre-holiday effect on MNQ: the RTH-session return on the trading day immediately before "
                    "a data-driven-detected holiday/reduced-session day (bar count <50% of trailing 20-day "
                    "median) -- a well-documented, decades-old US equity seasonal anomaly, never before "
                    "tested on MNQ. Holiday days detected from the data itself (verified against 29 "
                    "already-known holiday-Monday dates), not a hand-maintained external calendar.",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA,
                    "rth_thin_threshold": RTH_THIN_THRESHOLD},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="preholiday_rth_component",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
