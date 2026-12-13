"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.316+) --
Alternative-sampling directional discovery track for MNQ. Mechanism
family #1: EXHAUSTION -> REVERSAL, tested identically across all four
representations (1-minute time bars, causal volume bars, causal dollar
bars, causal BVC-imbalance bars) in a single run, per the owner's own
explicit instruction: representation is part of the registered
hypothesis, not chosen after seeing results, and all results are
reported together, never cherry-picked.

Named loser, market-behavior mechanism (Part I Sec 13): within a
directional streak (>=3 consecutive same-direction bars, causal-by-
design, fires at the bar that FIRST completes the streak -- learned
directly from MNQ_SMBR1's own confirmed retrospective-lookahead flaw,
v22.100), the triggering bar's own RANGE relative to the streak's own
prior bars is used to classify momentum quality: EXHAUSTION = the
triggering bar's own range is SMALLER than the mean range of the
(min_streak-1) prior bars in the streak (deceleration -- the push is
running out of steam even as direction persists); ACCELERATION = the
triggering bar's own range is LARGER or equal (the push is still
gaining force). EXHAUSTION account: deceleration within an ongoing
push reflects genuine momentum loss, predicting REVERSAL. ACCELERATION
account: continued force predicts CONTINUATION. Both accounts tested
with equal seriousness for BOTH regimes (an exhausted push could still
continue; an accelerating push could still revert) -- no direction
assumed for either subset.

Construction: for 1-minute time bars, RTH-only (to_rth), day-boundary
-aware streak/lookback (a streak never crosses a day boundary). For
volume/dollar/BVC-imbalance bars, reuses engine.features.alt_bars
(already boundary-case validated) -- the accumulator itself never
produces cross-day bars, and the streak/lookback logic here additionally
resets at any day-boundary crossing between adjacent bars. Forward
return measured in the SAME bar-type's own units (1/3/5 bars forward),
signed onto the streak's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered FORMAL hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely
untouched throughout.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars, build_dollar_bars, build_bvc_imbalance_bars
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

MIN_STREAK = 3
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_exhaustion_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    dates = bars.index.date
    d = np.sign(bars["close"] - bars["open"]).to_numpy()
    n = len(bars)
    streak = np.zeros(n, dtype=int)
    for i in range(n):
        if d[i] == 0:
            streak[i] = 0
        elif i > 0 and d[i] == d[i - 1] and streak[i - 1] > 0 and dates[i] == dates[i - 1]:
            streak[i] = streak[i - 1] + 1
        else:
            streak[i] = 1
    is_event = streak == MIN_STREAK

    rng = (bars["high"] - bars["low"]).to_numpy()
    prior_mean_rng = np.full(n, np.nan)
    for i in range(n):
        if is_event[i] and i >= MIN_STREAK - 1:
            prior_mean_rng[i] = rng[i - MIN_STREAK + 1: i].mean()

    bars["is_event"] = is_event
    bars["cur_rng"] = rng
    bars["prior_mean_rng"] = prior_mean_rng
    bars["direction"] = d

    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str, unit: str):
    print(f"\n{'-' * 90}\n{label}\n{'-' * 90}")
    events = df[df["is_event"] & df["prior_mean_rng"].notna()].copy()
    exhaustion_g = events[events["cur_rng"] < events["prior_mean_rng"]]
    acceleration_g = events[events["cur_rng"] >= events["prior_mean_rng"]]
    print(f"  n streak-completion events: {len(events):,} (EXHAUSTION n={len(exhaustion_g):,}, ACCELERATION n={len(acceleration_g):,})")

    for name, sub_g in [("EXHAUSTION (decelerating)", exhaustion_g), ("ACCELERATION (still expanding)", acceleration_g)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_BARS:
            col = f"fwd_ret_{h}b"
            sub = sub_g.dropna(subset=[col])
            if len(sub) < 30:
                print(f"    horizon={h}{unit}: too few obs (n={len(sub)}), skipping")
                continue
            signed = sub[col] * sub["direction"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    horizon={h}{unit}: n={len(sub):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def run_representation(rep_name: str, bars: pd.DataFrame, unit: str):
    print(f"\n{'=' * 90}\nREPRESENTATION: {rep_name} (n bars = {len(bars):,})\n{'=' * 90}")
    sig = build_exhaustion_signal(bars)
    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]
    run_block(dev, f"{rep_name} -- DEVELOPMENT ({DEV_START}..{DEV_END})", unit)
    run_block(val, f"{rep_name} -- VALIDATION ({VAL_START}..{VAL_END})", unit)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building all four representations (this run tests the IDENTICAL exhaustion construction on each)...")
    run_representation("1-MINUTE TIME BARS", rth, "m")

    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("VOLUME BARS", vbars, "b")

    dbars = build_dollar_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("DOLLAR BARS", dbars, "b")

    ibars = build_bvc_imbalance_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("BVC-IMBALANCE BARS", ibars, "b")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests EXHAUSTION (range-deceleration within a directional streak) vs. ACCELERATION,")
    print("identically across all 4 representations -- registered together, no cherry-picking.")


if __name__ == "__main__":
    main()
