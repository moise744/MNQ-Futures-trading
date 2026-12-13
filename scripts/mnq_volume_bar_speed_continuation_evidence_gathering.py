"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.308+) --
Alternative-sampling directional discovery track for MNQ. Screen #3: a
genuinely activity-native mechanism with NO fixed-time-bar analogue at
all -- the SPEED at which a volume bar fills (real elapsed clock time to
accumulate the bar's own fixed volume threshold). This state variable
does not exist in clock-time bar space (every 1-minute bar takes exactly
one minute by construction); it is a direct, distinctive product of
sampling by activity instead of time, and directly answers the owner's
own framing question -- is there directional information visible ONLY
under this representation?

Named loser, market-behavior mechanism (Part I Sec 13): a volume bar
that fills UNUSUALLY FAST (many bars-worth of typical volume packed into
very little real time) reflects a burst of urgent, concentrated
one-sided flow -- either (a) CONTINUATION: genuine urgency (news,
liquidation, a real imbalance) that should persist past the bar's own
close, or (b) EXHAUSTION/REVERSAL: the burst itself IS the climax, and
once it is absorbed normal two-sided liquidity reasserts. A volume bar
that fills UNUSUALLY SLOWLY reflects a comparatively quiet, low-urgency
period -- tested with the same two accounts, no direction assumed for
either speed regime.

Construction: reuses engine.features.alt_bars.build_volume_bars
(causal, already boundary-case validated) -- output already carries each
bar's own real-time "start" and "end" timestamps. Bar duration = (end -
start) in seconds; causally z-scored against a trailing rolling window
of prior bar durations (same window size as the extreme-move screen,
v22.308, for consistency); FAST = bottom decile of duration (fills
quickly), SLOW = top decile (fills slowly). Direction = sign(close -
open) of the bar itself. Forward return measured in volume-bar units
(1/3/5 bars forward), signed onto the triggering bar's own direction.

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
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

DURATION_ZSCORE_WINDOW_BARS = 1100
SPEED_DECILE = 0.10  # bottom decile = FAST, top decile = SLOW
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    bars["duration_s"] = (pd.to_datetime(bars["end"]) - pd.to_datetime(bars["start"])).dt.total_seconds()
    # causal z-score of duration against a trailing window of prior bars' own durations
    trailing_mean = bars["duration_s"].rolling(DURATION_ZSCORE_WINDOW_BARS, min_periods=390).mean().shift(1)
    trailing_std = bars["duration_s"].rolling(DURATION_ZSCORE_WINDOW_BARS, min_periods=390).std().shift(1)
    bars["duration_z"] = (bars["duration_s"] - trailing_mean) / trailing_std
    bars["direction"] = np.sign(bars["close"] - bars["open"])
    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    valid = df.dropna(subset=["duration_z"])
    valid = valid[valid["direction"] != 0]
    fast_thresh = valid["duration_z"].quantile(SPEED_DECILE)
    slow_thresh = valid["duration_z"].quantile(1 - SPEED_DECILE)
    fast_g = valid[valid["duration_z"] <= fast_thresh]
    slow_g = valid[valid["duration_z"] >= slow_thresh]
    print(f"  n bars total: {len(valid):,} (FAST n={len(fast_g):,}, SLOW n={len(slow_g):,})")
    print(f"  median duration: {valid['duration_s'].median():.1f}s overall, "
          f"{fast_g['duration_s'].median():.1f}s (FAST), {slow_g['duration_s'].median():.1f}s (SLOW)")

    for name, sub_g in [("FAST", fast_g), ("SLOW", slow_g)]:
        print(f"  -- {name} subset --")
        for h in FORWARD_HORIZONS_BARS:
            col = f"fwd_ret_{h}b"
            sub = sub_g.dropna(subset=[col])
            if len(sub) < 30:
                print(f"    horizon={h}b: too few obs (n={len(sub)}), skipping")
                continue
            signed = sub[col] * sub["direction"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    horizon={h}b: n={len(sub):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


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
    print("Tests volume-bar SPEED (real elapsed time to fill) as a directional predictor --")
    print("a state variable with NO fixed-time-bar analogue, genuinely native to activity sampling.")


if __name__ == "__main__":
    main()
