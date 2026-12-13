"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.309+) --
Alternative-sampling directional discovery track for MNQ. Screen #4: a
"failed move and subsequent response" mechanism (per the owner's own
explicitly requested category), sampled in volume-bar space -- a rolling
N-volume-bar Donchian-style channel, tested for a FAILED breakout (the
channel is intruded upon intrabar but the bar's own close ends back
inside it).

Named loser, market-behavior mechanism (Part I Sec 13): a bar that
probes beyond a recent activity-defined range but fails to hold the
break reflects a rejected attempt to establish a new price level --
stop-hunting or a probe by aggressive but ultimately unsuccessful flow.
FADE account: the failed probe confirms the range still holds, and
traders positioned for the breakout are the structurally forced
counterparty once it fails (a classic "Turtle Soup" style account,
already tested on daily time bars, v22.151, NULL there). CONTINUATION
account: a probe this far, even if not immediately held, reflects
genuine building pressure that resolves in the same direction shortly
after. Both tested with equal seriousness -- distinct from v22.151
(daily time bars, a materially different sampling scale) by testing the
identical mechanism-shape at volume-bar granularity instead.

Construction: reuses engine.features.alt_bars.build_volume_bars
(causal, already boundary-case validated). Rolling N=20-volume-bar
high/low channel, shifted by 1 bar (strictly prior bars only, no
lookahead); a failed-breakout event = a bar whose own high/low exceeds
the channel but whose own close ends back inside it; fade/continuation
direction defined relative to the probe's own side (up-probe -> fade
short / continuation long). Forward return in volume-bar units
(1/3/5 bars forward).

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

CHANNEL_WINDOW_BARS = 20
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    channel_high = bars["high"].rolling(CHANNEL_WINDOW_BARS, min_periods=CHANNEL_WINDOW_BARS).max().shift(1)
    channel_low = bars["low"].rolling(CHANNEL_WINDOW_BARS, min_periods=CHANNEL_WINDOW_BARS).min().shift(1)

    probed_up = bars["high"] > channel_high
    probed_down = bars["low"] < channel_low
    failed_up = probed_up & (bars["close"] <= channel_high)
    failed_down = probed_down & (bars["close"] >= channel_low)

    event_dir = np.zeros(len(bars), dtype=int)
    # up-probe fails -> fade direction is DOWN (-1); down-probe fails -> fade direction is UP (+1)
    event_dir[failed_up.to_numpy(dtype=bool) & ~failed_down.to_numpy(dtype=bool)] = -1
    event_dir[failed_down.to_numpy(dtype=bool) & ~failed_up.to_numpy(dtype=bool)] = 1
    bars["fade_dir"] = event_dir

    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["fade_dir"] != 0].copy()
    print(f"  n failed-breakout events: {len(events):,} "
          f"({(events['fade_dir']==1).sum():,} failed-down-probe/fade-up, {(events['fade_dir']==-1).sum():,} failed-up-probe/fade-down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_{h}b"
        sub = events.dropna(subset=[col])
        signed = sub[col] * sub["fade_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FADE (rejection confirmed)" if res.point_estimate > 0 else "CONTINUATION (probe direction wins)"
        print(f"    horizon={h}b: n={len(sub):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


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
    print("Tests a failed-breakout/rejection mechanism at a 20-volume-bar rolling channel --")
    print("'failed moves and subsequent response,' sampled in activity time rather than clock time.")


if __name__ == "__main__":
    main()
