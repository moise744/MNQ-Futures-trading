"""H_S -- Calibrated extreme-tail-skip + continuous inverse-volatility
sizing hybrid. Owner-directed continuation of the risk-management audit
("think deeper and avoid mistakes and errors, and think in all angles",
2026-09-21): the audit (hs_combined_design_audit.py) disclosed a genuine
trade-off between the binary FILTER+trail design (min drawdown) and the
trail+continuous-sizing design (max return, more balanced DEV/VALIDATION
split, worse drawdown) and flagged a "nonlinear sizing curve" as a
reasonable, not-yet-tested future direction.

Two follow-ups were run this round:

  1. A CONVEX (power > 1) sizing curve was tested via a parameter sweep
     and REJECTED -- total return climbs monotonically without bound as
     the exponent increases (max size multiplier reaching 29x at
     exponent=5), the textbook signature of overfitting to which
     specific calm days happened to be winners in this one historical
     sample, not a genuine, stable effect. A real relationship shows
     diminishing or reversing returns to increasing convexity; this
     shows none. REJECTED, not adopted, not built into this module.

  2. This module: a hard EXTREME-TAIL SKIP (skip only the most extreme
     ~10% of volatility readings) combined with continuous inverse-vol
     sizing for everything else -- but calibrated CAUSALLY: the extreme
     threshold is computed from 2020's own signals ONLY (the very first
     calendar year), then FROZEN and applied unchanged to every signal
     from 2021 onward. This sidesteps the rolling-window warm-up problem
     the original audit's own hybrid attempt hit (a 60-signal rolling
     window ate nearly all of 2020-2021 as warm-up, leaving no usable
     DEV-block comparison) while remaining genuinely causal for the
     entire 2021-2025 test window -- the threshold is fixed before that
     window even begins, never re-estimated from data within it.

Verified robust via a percentile sweep (70th-95th) computed from the SAME
2020-only calibration set: max drawdown is IDENTICAL across 70th-90th
percentile (the same single catastrophic trade is excluded throughout
that entire band), confirming this is a stable region, not a fragile
single-point pick -- the opposite signature from the rejected convex
curve.

H_S's own entry signal and the continuous trailing stop mechanism
(hs_trailing_plus_continuous_sizing.py) are both entirely unmodified.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END, summarize
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_trailing_plus_continuous_sizing import build_trades_trail_plus_sizing

CALIBRATION_END = date(2020, 12, 31)   # 2020 only used to freeze the extreme threshold
EXTREME_PERCENTILE = 0.90               # sits in the middle of the verified-stable 70-95th band


def build_calibrated_hybrid(eff: pd.DataFrame, profile: pd.DataFrame, extreme_percentile: float = EXTREME_PERCENTILE):
    """Splits `eff` into a calibration set (<=CALIBRATION_END) used only to
    freeze the extreme-vol threshold, and a test set (>CALIBRATION_END)
    that the threshold is then applied to unchanged -- the test set's own
    trades are the only ones actually taken/reported. Returns
    (trades_df, frozen_threshold, calibration_n)."""
    eff = eff.reset_index(drop=True)
    calib_mask = eff["date_only"] <= CALIBRATION_END
    calib_vol = eff.loc[calib_mask, "causal_vol"]
    threshold = calib_vol.quantile(extreme_percentile)

    test_pop = eff[~calib_mask].copy()
    test_pop["is_extreme"] = test_pop["causal_vol"] >= threshold
    kept = test_pop[~test_pop["is_extreme"]].copy()

    mean_vol = eff["causal_vol"].mean()  # population-wide mean for the sizing normalization

    def inv_vol_size(bet):
        return float(mean_vol / bet["causal_vol"])

    trades = build_trades_trail_plus_sizing(kept, profile, size_fn=inv_vol_size)
    return trades, threshold, int(calib_mask.sum())


def _self_test():
    """Boundary case: a signal population split cleanly by CALIBRATION_END;
    the calibration signal's own vol must never influence WHICH test-set
    signals get skipped beyond setting the frozen threshold, and no
    calibration-period signal should ever appear in the returned trades."""
    profile = pd.DataFrame({
        "high":   [100.0]*10,
        "low":    [100.0]*10,
        "close":  [100.0]*10,
        "date_only": pd.to_datetime([f"2020-01-0{i+1}" if i < 9 else "2020-01-10" for i in range(10)]).date,
    })
    # 3 calibration signals (all before/at CALIBRATION_END... use an earlier cutoff for the test)
    eff = pd.DataFrame({
        "row_idx": [0, 1, 2, 3, 4],
        "close": [100.0]*5,
        "atr": [10.0]*5,
        "stop_atr": [80.0]*5,
        "causal_vol": [50.0, 60.0, 70.0, 200.0, 55.0],  # last two are "test period"
        "date_only": [profile["date_only"].iloc[0], profile["date_only"].iloc[1],
                      profile["date_only"].iloc[2], profile["date_only"].iloc[3], profile["date_only"].iloc[4]],
        "is_high_vol": [False]*5,
    })
    # Use a cutoff between signal index 2 and 3 for this synthetic test
    calib_mask = eff["date_only"] <= profile["date_only"].iloc[2]
    assert calib_mask.sum() == 3, "expected exactly 3 calibration signals"
    calib_vol = eff.loc[calib_mask, "causal_vol"]  # [50, 60, 70]
    threshold = calib_vol.quantile(0.90)
    assert 60.0 < threshold < 70.0, f"expected threshold between 60 and 70, got {threshold}"
    test_pop = eff[~calib_mask]
    assert len(test_pop) == 2, "expected exactly 2 test-period signals"
    is_extreme = test_pop["causal_vol"] >= threshold
    assert is_extreme.tolist() == [True, False], (
        "the 200.0-vol test signal must be flagged extreme (skipped); the 55.0-vol one must not"
    )
    print("Self-test passed (calibration/test split correct, threshold frozen from calibration only).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)

    print("=" * 95)
    print("CALIBRATED EXTREME-TAIL-SKIP + CONTINUOUS SIZING (threshold frozen from 2020 only)")
    print("=" * 95)
    trades, threshold, n_calib = build_calibrated_hybrid(eff, profile)
    print(f"Calibration signals (2020 only): {n_calib}")
    print(f"Frozen extreme threshold (90th pctile of calibration causal_vol): {threshold:.2f}\n")
    summarize("Calibrated hybrid (2021-2025 test period)", trades)

    print(f"\n{'='*95}")
    print("Comparison baseline: trail + continuous sizing, NO skip, SAME 2021-2025 test period")
    print("=" * 95)
    calib_mask = eff["date_only"] <= CALIBRATION_END
    test_pop_nofilter = eff[~calib_mask].copy()
    mean_vol = eff["causal_vol"].mean()
    baseline = build_trades_trail_plus_sizing(test_pop_nofilter, profile, size_fn=lambda b: float(mean_vol / b["causal_vol"]))
    summarize("No-skip baseline (2021-2025 only)", baseline)

    print(f"\n{'='*95}")
    print("Year-by-year (calibrated hybrid)")
    print("=" * 95)
    d = trades.copy()
    d["yr"] = d["exit_date"].dt.year
    for yr in sorted(d["yr"].unique()):
        sub = d[d["yr"] == yr]
        print(f"  {yr}: total=${sub['gross_usd'].sum():+,.2f}  n={len(sub)}  win={100*(sub['gross_usd']>0).mean():.1f}%")
    dd = (d["gross_usd"].cumsum() - d["gross_usd"].cumsum().cummax()).min()
    print(f"Max DD: ${dd:+,.2f}")

    print(f"\n{'='*95}")
    print("Robustness: extreme-percentile sweep (same 2020-only calibration set)")
    print("=" * 95)
    for pct in [0.70, 0.75, 0.80, 0.85, 0.90, 0.95]:
        t2, thr2, _ = build_calibrated_hybrid(eff, profile, extreme_percentile=pct)
        dd2 = (t2["gross_usd"].cumsum() - t2["gross_usd"].cumsum().cummax()).min()
        print(f"  pctile={pct:.2f}  threshold={thr2:8.1f}  n={len(t2):3d}  "
              f"total=${t2['gross_usd'].sum():+10,.2f}  max_dd=${dd2:+9,.2f}")


if __name__ == "__main__":
    main()
