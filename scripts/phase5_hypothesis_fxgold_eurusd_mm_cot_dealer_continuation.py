"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis MM: CFTC
Dealer/Intermediary positioning, mechanical-hedging continuation channel.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`. Reuses
the already-established CFTC-positioning-family methodology exactly (52-
week rolling z-score, 3-day publish lag, 7-day forward window,
block_bootstrap_correlation) but on Dealer/Intermediary positioning, the
third and final major CFTC TFF trader classification for this track,
predicting CONTINUATION (positive sign, matching Asset Manager's own
prediction) via a mechanical-hedging-flow story distinct from Asset
Manager's own real-money-conviction story.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample
from engine.fxgold_eurusd_variant_budget import log_trial

ALPHA = 0.05
COT_PATH = "data/cftc_cot/eurusd_tff_weekly_dealer.csv"
SYMBOL = "eurusd"
ROLL_WINDOW_WEEKS = 52
PUBLISH_LAG_DAYS = 3
FORWARD_WINDOW_DAYS = 7

DEV_START, DEV_END = "2011-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_cot_zscore() -> pd.DataFrame:
    cot = pd.read_csv(COT_PATH)
    cot["report_date"] = pd.to_datetime(cot["report_date"])
    cot = cot.sort_values("report_date").reset_index(drop=True)
    roll_mean = cot["net_dealer_position"].rolling(ROLL_WINDOW_WEEKS, min_periods=ROLL_WINDOW_WEEKS).mean()
    roll_std = cot["net_dealer_position"].rolling(ROLL_WINDOW_WEEKS, min_periods=ROLL_WINDOW_WEEKS).std()
    cot["z"] = (cot["net_dealer_position"] - roll_mean) / roll_std
    cot["predictor_available_date"] = cot["report_date"] + pd.Timedelta(days=PUBLISH_LAG_DAYS)
    cot["forward_target_date"] = cot["predictor_available_date"] + pd.Timedelta(days=FORWARD_WINDOW_DAYS)
    return cot.dropna(subset=["z"])


def build_panel(cot: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    sub = cot[(cot["report_date"] >= start) & (cot["report_date"] <= end)].copy()

    minute = load_range(SYMBOL, start, str(pd.to_datetime(end) + pd.Timedelta(days=14)))
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)[["date_only", "close"]]

    entry = pd.merge_asof(
        sub.sort_values("predictor_available_date"), daily,
        left_on="predictor_available_date", right_on="date_only", direction="forward",
    ).rename(columns={"close": "entry_close", "date_only": "entry_date"})

    exit_ = pd.merge_asof(
        entry.sort_values("forward_target_date"), daily,
        left_on="forward_target_date", right_on="date_only", direction="forward",
    ).rename(columns={"close": "exit_close", "date_only": "exit_date"})

    exit_ = exit_.dropna(subset=["entry_close", "exit_close"])
    exit_["fwd_ret"] = np.log(exit_["exit_close"]) - np.log(exit_["entry_close"])
    return exit_


def main():
    print("Loading CFTC EUR/USD Dealer/Intermediary positioning and computing 52-week rolling z-score...")
    cot = build_cot_zscore()
    print(f"  {len(cot)} weekly observations with a valid z-score (after 52-week burn-in)")

    print("\n" + "=" * 78)
    print(f"GATE 1 -- Development block ({DEV_START} to {DEV_END})")
    print("=" * 78)
    dev_panel = build_panel(cot, DEV_START, DEV_END)
    print(f"  {len(dev_panel)} matched weekly observations")
    dev_res = block_bootstrap_correlation(
        dev_panel["z"].tolist(), dev_panel["fwd_ret"].tolist(), block_size=4, n_bootstrap=5000, seed=0,
    )
    print(f"  n={dev_res.n_observations}, r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}, "
          f"CI=[{dev_res.ci_low:+.4f},{dev_res.ci_high:+.4f}]")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print(f"GATE 2 -- Validation block ({VAL_START} to {VAL_END}), reported for transparency")
    print("=" * 78)
    val_panel = build_panel(cot, VAL_START, VAL_END)
    print(f"  {len(val_panel)} matched weekly observations")
    val_res = block_bootstrap_correlation(
        val_panel["z"].tolist(), val_panel["fwd_ret"].tolist(), block_size=4, n_bootstrap=5000, seed=0,
    )
    print(f"  n={val_res.n_observations}, r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}, "
          f"CI=[{val_res.ci_low:+.4f},{val_res.ci_high:+.4f}]")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_EURUSD_MM RESULT: Dealer COT z-score -> 1-week forward EUR/USD log return")
    print("=" * 78)
    print(f"Dev:  n={dev_res.n_observations}, r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}")
    print(f"Val:  n={val_res.n_observations}, r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_EURUSD_MM {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_MM_cot_dealer_continuation",
        description="CFTC Dealer/Intermediary net positioning, 52-week rolling z-score, vs 1-week forward "
                    "EUR/USD log return -- the third and final major CFTC TFF trader classification for this "
                    "track (after Leveraged Money and Asset Manager), a mechanical-hedging-flow continuation "
                    "channel, raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive", "roll_window_weeks": ROLL_WINDOW_WEEKS,
            "publish_lag_days": PUBLISH_LAG_DAYS, "forward_window_days": FORWARD_WINDOW_DAYS,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split=f"{DEV_START}..{DEV_END} development block",
        phase="5",
        n_bets=dev_res.n_observations,
        sharpe_ratio=None,
        return_series=dev_panel["fwd_ret"].tolist(),
        return_series_horizon="1w",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
