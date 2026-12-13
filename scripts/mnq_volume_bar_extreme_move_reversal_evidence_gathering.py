"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.307+) --
Alternative-sampling directional discovery track for MNQ. Screen #2: the
volume-bar analogue of this program's own single most-tested base
candidate (v19.1, extreme 5-minute-return-z-score reversal, MARGINAL) --
does an unusually large per-volume-bar return, sampled in activity time
rather than clock time, show a cleaner reversal/continuation signature
than the original time-bar version?

Named loser, market-behavior mechanism (Part I Sec 13): an unusually
large return PER UNIT OF TRADING ACTIVITY (not per unit of clock time)
is a more theoretically clean measure of aggressive order flow
temporarily pushing price through resting liquidity -- a large return
achieved over a SHORT volume-bar (little activity needed to move price
far) is arguably a purer "aggression" signal than the same price move
diluted or concentrated by an arbitrary clock-time window. REVERSAL
account: late entrants chasing the move are the structurally slow/
forced counterparty. CONTINUATION account: genuine information-driven
move, participants under-react. Both tested with equal seriousness, per
this program's own standing discipline (Part I Sec 11).

Construction: reuses engine.features.alt_bars.build_volume_bars
(causal, already boundary-case validated). Per-bar log return,
causally z-scored against a trailing rolling window (in volume-bar
units, sized to approximate the ~20-trading-day window used in the
original time-bar screen: with ~55 volume bars/day on average,
window = 1100 bars). Top/bottom decile (computed per-block, matching
v19.1's own established convention) = "extreme" bar. Forward return
measured in VOLUME-BAR units (1/3/5 bars forward), a genuine, disclosed
feature of this representation.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars
from engine.features.significance import block_bootstrap_correlation
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

ZSCORE_WINDOW_BARS = 1100  # ~20 trading days at ~55 volume-bars/day average
EXTREME_PERCENTILE = 0.90
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    bars["log_close"] = np.log(bars["close"])
    bars["ret"] = bars["log_close"].diff()
    bars["ret_vol"] = bars["ret"].rolling(ZSCORE_WINDOW_BARS, min_periods=390).std().shift(1)
    bars["ret_z"] = bars["ret"] / bars["ret_vol"]
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = bars["log_close"].shift(-h) - bars["log_close"]
    return bars


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    valid = df.dropna(subset=["ret_z"])
    hi = valid["ret_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = valid[(valid["ret_z"] >= hi) | (valid["ret_z"] <= lo)]
    print(f"  n bars total: {len(valid):,}, extreme-move bars (top/bottom {int((1 - EXTREME_PERCENTILE) * 100)}%): "
          f"{len(extreme):,} ({len(extreme) / len(valid) * 100:.1f}%)")

    for h in FORWARD_HORIZONS_BARS:
        sub = extreme.dropna(subset=[f"fwd_ret_{h}b"])
        if len(sub) < 30:
            print(f"  horizon={h}b: too few obs (n={len(sub)}), skipping")
            continue
        xs = sub["ret_z"].to_numpy()
        ys = sub[f"fwd_ret_{h}b"].to_numpy()
        res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "REVERSAL-leaning" if res.point_estimate < 0 else "CONTINUATION-leaning"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  horizon={h}b: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print("Building causal volume bars (reusing v22.307's own construction, target 60 bars/day)...")
    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    print(f"Total volume bars: {len(vbars):,}")

    sig = build_signal(vbars)
    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the volume-bar analogue of v19.1's own extreme-move-reversal base candidate --")
    print("does sampling by activity rather than clock time sharpen the already-documented MARGINAL effect?")


if __name__ == "__main__":
    main()
