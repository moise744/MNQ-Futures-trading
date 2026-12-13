"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.177+)
-- continuing the fourth-independent-directional-edge search with a
genuinely fresh structural combination: the classical CONVERGING TRIANGLE
/ SYMMETRICAL WEDGE pattern (successive swing highs DECREASING while
successive swing lows INCREASING -- a compressing range) and its own
eventual breakout direction. Distinct from every already-tested swing
-point construction (structural break/reclaim, v19.6/19.8/21.-series;
Fibonacci retracement, v22.72; level-age conditioning, v22.74) -- none of
which required a genuine two-sided CONVERGENCE of both boundaries at
once, the defining feature of this classical chart pattern.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: COMPRESSION-RELEASE/BREAKOUT-CONTINUATION account -- a
genuinely converging range reflects a real supply/demand equilibrium
narrowing toward resolution; whichever side breaks first reflects the
side that gives way, and the move should continue in that direction as
the compressed energy releases, with participants defending the broken
boundary (fading the breakout) the structurally disadvantaged side. This
is the classical technical-analysis prediction for this exact pattern.
FALSE-BREAKOUT/FAKE-OUT account (equally plausible, tested with no less
seriousness): a genuinely converging, thinning range could instead
reflect a market with vanishing genuine two-sided interest, making a
"breakout" from it more likely a stop-hunt on the last remaining thin
liquidity that reverts once resolved, favoring reversal.

Construction: reuses the identical fractal-confirmed K=3 swing-point
detection from the already-tested swing-structure-break screen (v19.6)
verbatim, but extracts the actual ORDERED SEQUENCE of confirmed swing
highs and confirmed swing lows separately (not merely the single most
recent level of each, as the break/reclaim screens use). A converging-
triangle event fires the first time BOTH of the following hold
simultaneously at a bar: (1) the two most recently confirmed swing highs
are strictly decreasing, and (2) the two most recently confirmed swing
lows are strictly increasing -- i.e. both boundaries have compressed at
once, not merely one. The breakout direction is whichever boundary
(the now-active last swing high or last swing low) price closes beyond
first, mirroring the established swing-break convention. Forward
5/10/15-minute return signed onto the breakout's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025. Data scope: pure OHLC
only, RTH session only (Part I Sec 3).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth

SWING_K = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def detect_swings(df: pd.DataFrame, swing_k: int = SWING_K):
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    n = len(df)
    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        window_h = highs[i - swing_k:i + swing_k + 1]
        if highs[i] == window_h.max() and (highs[i] > highs[i - swing_k:i]).all() and (highs[i] > highs[i + 1:i + swing_k + 1]).all():
            is_swing_high[i] = True
        window_l = lows[i - swing_k:i + swing_k + 1]
        if lows[i] == window_l.min() and (lows[i] < lows[i - swing_k:i]).all() and (lows[i] < lows[i + 1:i + swing_k + 1]).all():
            is_swing_low[i] = True
    return is_swing_high, is_swing_low


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    closes = df["close"].to_numpy()
    n = len(df)
    is_swing_high, is_swing_low = detect_swings(df)

    # Track the two most recently CONFIRMED swing highs/lows available AT each bar (confirmation
    # lag: a swing at index i is only usable starting at bar i+SWING_K, never earlier).
    last2_high = [np.nan, np.nan]
    last2_low = [np.nan, np.nan]
    breakout_dir = np.zeros(n, dtype=int)
    triangle_active = False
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
        converging = (not np.isnan(h0) and not np.isnan(h1) and h1 < h0) and \
                     (not np.isnan(l0) and not np.isnan(l1) and l1 > l0)

        if converging and not triangle_active:
            triangle_active = True
            active_hi, active_lo = h1, l1

        if triangle_active:
            if closes[i] > active_hi:
                breakout_dir[i] = 1
                triangle_active = False
            elif closes[i] < active_lo:
                breakout_dir[i] = -1
                triangle_active = False
            elif not converging:
                # the swing structure moved on without a breakout (e.g. a new swing broke the
                # convergence condition itself) -- reset, a fresh triangle must re-form
                triangle_active = False

    df["breakout_dir"] = breakout_dir
    for h in FORWARD_HORIZONS_MIN:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["breakout_dir"]
    return df


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["breakout_dir"] != 0]
    print(f"  n converging-triangle breakout events: {len(events):,} "
          f"({(events['breakout_dir'] == 1).sum():,} upward, {(events['breakout_dir'] == -1).sum():,} downward)")
    if len(events) < 30:
        print("  too few events, skipping")
        return
    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_signed_{h}m"
        signed = events[col].dropna().tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "BREAKOUT-CONTINUATION" if res.point_estimate > 0 else "FALSE-BREAKOUT/REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Detecting converging-triangle (compressing swing-high/swing-low) breakout events...")
    signal = build_signal(rth)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Classical converging-triangle/symmetrical-wedge pattern, genuinely distinct from every prior")
    print("swing-point construction (requires BOTH boundaries compressing at once). Breakout-continuation")
    print("and false-breakout/reversal pre-registered as equally plausible outcomes.")


if __name__ == "__main__":
    main()
