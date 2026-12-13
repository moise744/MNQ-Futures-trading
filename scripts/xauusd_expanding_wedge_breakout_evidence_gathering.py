"""XAU/USD track (RESEARCH_RULES.md v22.179+) -- the expanding wedge (megaphone)
breakout construction just tested on MNQ (v22.179, MARGINAL), applied
fresh to XAU/USD -- no prior swing-point infrastructure has been built
for this track before this screen. Built and parameterized independently
per Part I Sec 2/22's own cross-asset-independence requirement, no
assumption the MNQ result transfers.

Mechanism, named loser, both tested equally -- identical framing to the
MNQ screen: EXHAUSTION/REVERSAL (an expanding, broadening range reflects
increasingly erratic two-sided participation, a precursor to
capitulation/reversal) vs. ACCELERATION/CONTINUATION (a genuinely
expanding range reflects a real, strengthening trend).

Construction: NY-session-only 1-minute bars (`build_ny_session`, already
-established convention); reuses the identical generic `detect_swings`
fractal-confirmation logic from the MNQ screens verbatim (works on any
DataFrame with high/low columns, no MNQ-specific assumption), K=3;
tracks the two most recently confirmed swing highs/lows; an expanding-
wedge event fires when both diverge simultaneously; breakout direction =
whichever boundary price closes beyond first. Forward 5/10/15-minute
return signed onto the breakout's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_converging_triangle_breakout_evidence_gathering import detect_swings
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

SWING_K = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["log_close"] = np.log(ny["close"])
    highs = ny["high"].to_numpy()
    lows = ny["low"].to_numpy()
    closes = ny["close"].to_numpy()
    n = len(ny)
    is_swing_high, is_swing_low = detect_swings(ny, swing_k=SWING_K)

    last2_high = [np.nan, np.nan]
    last2_low = [np.nan, np.nan]
    breakout_dir = np.zeros(n, dtype=int)
    wedge_active = False
    active_hi, active_lo = np.nan, np.nan

    for i in range(n):
        confirm_idx = i - SWING_K
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                last2_high = [last2_high[1], highs[confirm_idx]]
            if is_swing_low[confirm_idx]:
                last2_low = [last2_low[1], lows[confirm_idx]]

        h0, h1 = last2_high
        l0, l1 = last2_low
        expanding = (not np.isnan(h0) and not np.isnan(h1) and h1 > h0) and \
                    (not np.isnan(l0) and not np.isnan(l1) and l1 < l0)

        if expanding and not wedge_active:
            wedge_active = True
            active_hi, active_lo = h1, l1

        if wedge_active:
            if closes[i] > active_hi:
                breakout_dir[i] = 1
                wedge_active = False
            elif closes[i] < active_lo:
                breakout_dir[i] = -1
                wedge_active = False
            elif not expanding:
                wedge_active = False

    ny["breakout_dir"] = breakout_dir
    for h in FORWARD_HORIZONS_MIN:
        fwd = ny["log_close"].shift(-h) - ny["log_close"]
        ny[f"fwd_ret_signed_{h}m"] = fwd * ny["breakout_dir"]
    return ny


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["breakout_dir"] != 0]
    print(f"  n expanding-wedge breakout events: {len(events):,} "
          f"({(events['breakout_dir'] == 1).sum():,} upward, {(events['breakout_dir'] == -1).sum():,} downward)")
    if len(events) < 30:
        print("  too few events, skipping")
        return
    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_signed_{h}m"
        signed = events[col].dropna().tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "ACCELERATION/CONTINUATION" if res.point_estimate > 0 else "EXHAUSTION/REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Detecting expanding-wedge (broadening swing-high/swing-low) breakout events...")
    signal = build_signal(ny)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-instrument test of MNQ's own v22.179 finding, built fresh, not assumed to transfer.")


if __name__ == "__main__":
    main()
