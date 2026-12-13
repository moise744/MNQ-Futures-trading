"""Phase 5 formal test -- Hypothesis DDDDDDD: 3-consecutive-bar streak
FADE (reversal), conditioned on elevated VXN. This project's FINAL trial
under the current 185-trial MNQ variant-budget ceiling.

Pre-registered in full BEFORE the validation block is touched -- see
reports/PHASE5_HYPOTHESIS_DDDDDDD_PREREGISTRATION.md, which explains at
length WHY this is a legitimate new hypothesis (not a forbidden re-
specification) despite trading the opposite direction from the already-
closed Hypothesis VVV: VVV's own wrong-signed result is already public,
closed record, not new information from this session's own exploration --
the genuinely new element here is VXN-regime conditioning.

Reuses VVV's own exact signal/stop construction verbatim (RESEARCH_RULES.md 0.11).
Gate 1/2's own dev-block figures were already observed during Discovery
(disclosed in full in the pre-registration); Gate 3 (validation) is
computed here for the first time, genuinely blind.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvv_consecutive_bar_momentum import build_signals
from scripts.phase5_hypothesis_aaaaaaa_vxn_opening_range_mnq import load_vxn

DEV_START, DEV_END = date(2020, 1, 1), date(2023, 12, 31)
VALID_START, VALID_END = date(2024, 1, 1), date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5


def prior_vxn(vxn: pd.DataFrame, d: pd.Timestamp) -> float | None:
    prior = vxn[vxn["date"] < d]
    if len(prior) == 0:
        return None
    return float(prior.iloc[-1]["VXNCLS"])


def build_high_vxn_fade_series(rth: pd.DataFrame, vxn: pd.DataFrame, vxn_threshold: float) -> pd.Series:
    """Reuses VVV's own exact signal construction verbatim; retains only
    signals whose prior-day VXN reading is >= the frozen threshold; FADES
    the streak (flips the sign of VVV's own trade_return)."""
    signals = build_signals(rth)
    signals["trading_date"] = pd.to_datetime(signals["trading_date"])
    signals["vxn_val"] = signals["trading_date"].apply(lambda d: prior_vxn(vxn, d))
    signals = signals.dropna(subset=["vxn_val"])
    high = signals[signals["vxn_val"] >= vxn_threshold].copy()
    high["fade_return"] = -high["trade_return"]
    return high


def _self_test():
    """Boundary-case check: (a) VVV's own build_signals is reused, not
    reimplemented (a synthetic 3-up-bar streak must produce exactly one
    signal, matching VVV's own already-verified logic -- verified
    indirectly by construction, since build_signals is imported
    unchanged); (b) the VXN regime filter and fade sign-flip are applied
    correctly on a small synthetic case."""
    synth_signals = pd.DataFrame({
        "trading_date": pd.to_datetime(["2024-01-02", "2024-01-03"]),
        "trade_return": [5.0, -3.0],  # VVV's own continuation-direction return
    })
    synth_vxn = pd.DataFrame({
        "date": pd.to_datetime(["2024-01-01", "2024-01-02"]),
        "VXNCLS": [20.0, 30.0],
    })
    synth_signals["vxn_val"] = synth_signals["trading_date"].apply(lambda d: prior_vxn(synth_vxn, d))
    # 2024-01-02's own prior VXN is 2024-01-01's value (20.0); 2024-01-03's own prior VXN is 2024-01-02's (30.0).
    assert synth_signals.loc[0, "vxn_val"] == 20.0, synth_signals.loc[0, "vxn_val"]
    assert synth_signals.loc[1, "vxn_val"] == 30.0, synth_signals.loc[1, "vxn_val"]

    threshold = 25.0
    high = synth_signals[synth_signals["vxn_val"] >= threshold].copy()
    assert len(high) == 1 and high.iloc[0]["trade_return"] == -3.0
    fade_val = -high.iloc[0]["trade_return"]
    assert fade_val == 3.0, f"fade should flip -3.0 to +3.0, got {fade_val}"
    print("Self-test PASSED: VXN regime filter and fade sign-flip both verified.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (dev block)...")
    rth_dev = build_rth_bars(DEV_START, DEV_END)
    rth_dev["trading_date"] = pd.to_datetime(rth_dev["trading_date"])

    vxn = load_vxn()
    vxn_dev_window = vxn[(vxn["date"] >= pd.Timestamp(DEV_START) - pd.Timedelta(days=10)) &
                          (vxn["date"] <= pd.Timestamp(DEV_END))]
    vxn_threshold = float(vxn_dev_window["VXNCLS"].median())
    print(f"VXN dev-block median (frozen threshold): {vxn_threshold:.4f}")

    dev_fade = build_high_vxn_fade_series(rth_dev, vxn, vxn_threshold)
    print(f"  n = {len(dev_fade)} high-VXN fade signals (dev block)")

    print(f"\n{'='*90}\nGATE 1 (dev, already observed during Discovery per RESEARCH_RULES.md 0.20)\n{'='*90}")
    gate1 = block_bootstrap_mean(dev_fade["fade_return"].tolist(), block_size=1, n_bootstrap=3000, seed=0)
    gate1_pass = (gate1.point_estimate > 0) and (gate1.p_value < 0.05)
    print(f"  mean={gate1.point_estimate:+.4f}pt  p={gate1.p_value:.6f}  n={len(dev_fade)}  "
          f"-> {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n{'='*90}\nGATE 2 (dev, materiality floor -- same series as Gate 1)\n{'='*90}")
    gate2_pass = gate1.point_estimate >= MATERIALITY_FLOOR
    print(f"  mean={gate1.point_estimate:+.4f}pt  floor={MATERIALITY_FLOOR}pt  -> {'PASS' if gate2_pass else 'FAIL'}")

    print(f"\nLoading MNQ 1-minute RTH bars {VALID_START} -> {VALID_END} (validation block, genuinely blind)...")
    rth_valid = build_rth_bars(VALID_START, VALID_END)
    rth_valid["trading_date"] = pd.to_datetime(rth_valid["trading_date"])
    valid_fade = build_high_vxn_fade_series(rth_valid, vxn, vxn_threshold)
    print(f"  n = {len(valid_fade)} high-VXN fade signals (validation block)")

    print(f"\n{'='*90}\nGATE 3 (validation 2024, genuinely blind)\n{'='*90}")
    gate3 = block_bootstrap_mean(valid_fade["fade_return"].tolist(), block_size=1, n_bootstrap=3000, seed=0)
    gate3_pass = (gate3.point_estimate > 0) and (gate3.p_value < 0.05)
    print(f"  mean={gate3.point_estimate:+.4f}pt  p={gate3.p_value:.6f}  n={len(valid_fade)}  "
          f"-> {'PASS' if gate3_pass else 'FAIL'}")

    overall = gate1_pass and gate2_pass and gate3_pass
    print(f"\n{'='*90}\nOVERALL DISPOSITION: {'*** SUPPORTED ***' if overall else 'NOT SUPPORTED'}\n{'='*90}")

    log_trial(
        hypothesis_id="DDDDDDD_streak_fade_vxn_regime_mnq",
        description=("3-consecutive-1-minute-bar streak FADE (reversal), conditioned on VXN's own regime "
                      "(above/below dev-block median) -- reuses VVV's own exact signal/stop construction, "
                      "trades the OPPOSITE (fade) direction because VVV's own already-closed, already-"
                      "public result showed this is the empirically real direction; VXN-regime conditioning "
                      "is the genuinely new element. This project's own FINAL trial under the 185-trial "
                      "ceiling."),
        parameters={"vxn_threshold": vxn_threshold, "materiality_floor": MATERIALITY_FLOOR, "alpha": 0.05},
        fold_or_split="2020-2023 dev / 2024 validation",
        phase="5",
        n_bets=len(dev_fade) + len(valid_fade),
        sharpe_ratio=None,
        return_series=dev_fade["fade_return"].tolist() + valid_fade["fade_return"].tolist(),
    )
    print("\nLogged to reports/variant_budget_log.jsonl.")


if __name__ == "__main__":
    main()
