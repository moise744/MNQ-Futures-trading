"""Phase 5 formal test -- Hypothesis PPPPPP (MNQ's own overnight/Globex
session TRADED VOLUME predicts the SAME trading day's own forward RTH
range).

See reports/PHASE5_HYPOTHESIS_PPPPPP_PREREGISTRATION.md for the full,
frozen mechanism, construction, and decision gates. Reuses
build_daily_rth_range unchanged (RESEARCH_RULES.md 0.11); the overnight-volume
window logic mirrors build_overnight_ranges' own already-verified
timestamp-boundary construction, adapted from range (max-min) to volume
(sum).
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
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ALPHA = 0.05


def build_overnight_volumes(full_minute: pd.DataFrame, trading_dates: list) -> pd.DataFrame:
    """For each trading day D (except the very first), the overnight
    volume is MNQ's own sum(volume) over NY timestamps strictly between
    the PRIOR trading day's own 16:00 ET RTH close instant and D's own
    09:30 ET RTH open instant -- identical timestamp-bound construction to
    build_overnight_ranges, adapted from max(high)-min(low) to sum(volume)."""
    full_minute = full_minute.sort_index()
    ny_ts = full_minute.index.tz_convert("America/New_York")
    vols = full_minute["volume"].to_numpy()

    rows = []
    for i in range(1, len(trading_dates)):
        prior_d = trading_dates[i - 1]
        today_d = trading_dates[i]
        window_start = pd.Timestamp(prior_d).tz_localize("America/New_York") + pd.Timedelta(hours=16)
        window_end = pd.Timestamp(today_d).tz_localize("America/New_York") + pd.Timedelta(hours=9, minutes=30)
        mask = (ny_ts >= window_start) & (ny_ts < window_end)
        if mask.sum() < 30:
            continue
        rows.append({
            "date": today_d,
            "overnight_volume": float(vols[mask].sum()),
        })
    return pd.DataFrame(rows)


def build_panel(start: date, end: date) -> pd.DataFrame:
    rth = build_rth_bars(start, end)
    trading_dates = sorted(rth["trading_date"].unique())
    daily_range = build_daily_rth_range(rth)

    full_minute = load_continuous_front_month(start, end)
    overnight_vol = build_overnight_volumes(full_minute, trading_dates)
    overnight_vol["date"] = pd.to_datetime(overnight_vol["date"])

    dr = daily_range.reset_index()
    dr.columns = ["date", "rth_range"]
    dr["date"] = pd.to_datetime(dr["date"])

    return overnight_vol.merge(dr, on="date", how="inner")


def run_gate(panel: pd.DataFrame, label: str) -> dict:
    r, p = stats.pearsonr(panel["overnight_volume"], panel["rth_range"])
    passed = bool((r > 0) and (p < ALPHA))
    print(f"\n{label}: n={len(panel)}  r={r:+.4f}  p={p:.6f}  -> {'PASS' if passed else 'FAIL'}")
    return {"n": len(panel), "r": float(r), "p": float(p), "passed": passed,
            "series": [float(x) for x in panel["rth_range"].tolist()]}


def _self_test():
    """Boundary-case verification: a 1-minute-bar volume series with a
    known overnight window must produce the correct summed volume, and a
    day whose overnight window has fewer than 30 bars must be excluded."""
    idx = pd.date_range("2023-01-02 21:00:00", periods=40, freq="5min", tz="UTC")
    full_minute = pd.DataFrame({"volume": [10.0] * 40}, index=idx)  # 40*10=400 total
    trading_dates = [date(2023, 1, 2), date(2023, 1, 3)]
    result = build_overnight_volumes(full_minute, trading_dates)
    assert len(result) == 1, result
    assert abs(result.iloc[0]["overnight_volume"] - 400.0) < 1e-9, result.iloc[0]["overnight_volume"]

    # Thin window (fewer than 30 bars) must be excluded.
    idx_thin = pd.date_range("2023-01-02 21:00:00", periods=5, freq="5min", tz="UTC")
    full_minute_thin = pd.DataFrame({"volume": [10.0] * 5}, index=idx_thin)
    result_thin = build_overnight_volumes(full_minute_thin, trading_dates)
    assert len(result_thin) == 0, result_thin
    print("Self-test passed (overnight-volume timestamp-window and thin-window-exclusion logic verified structurally).")


def main():
    _self_test()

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
        hypothesis_id="H_PPPPPP_overnight_volume_predicts_rth_range_mnq",
        description=(
            "MNQ's own overnight (Globex, non-RTH) session TRADED VOLUME "
            "predicts the SAME day's own forward RTH range -- a genuinely "
            "new predictor (volume, not price range) for the same "
            "overnight-session concept H_NNNNNN already validated, "
            "confirmed incremental over it via a joint OLS regression "
            "during Discovery (both independently significant, joint "
            "R^2=0.380 exceeding either alone)."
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
    print("\nTrial logged: H_PPPPPP_overnight_volume_predicts_rth_range_mnq")


if __name__ == "__main__":
    main()
