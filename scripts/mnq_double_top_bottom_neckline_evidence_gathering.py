"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.183+)
-- continuing the fourth-independent-directional-edge search with the
classical DOUBLE TOP / DOUBLE BOTTOM reversal pattern and its own
neckline break. Genuinely distinct geometric condition from both the
converging-triangle (v22.178, NULL) and expanding-wedge (v22.179-183,
MARGINAL but economically thin) screens -- neither requires
approximately EQUAL swing extremes, the defining feature of this
classical pattern.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: the classical TA prediction is REVERSAL -- a double top
(two swing highs at approximately the same level) reflects a level twice
rejected by genuine two-sided interest; a break of the intervening
"neckline" swing low confirms the reversal, with late longs still
positioned from the failed second test the structurally disadvantaged
side (mirror for double bottom: late shorts). A CONTINUATION account is
tested with no less seriousness -- a "double top" could simply reflect a
genuine, still-strong resistance the market probes twice before finally
breaking through it upward once absorbed, with neckline-break traders
the disadvantaged side if the level was never a real reversal signal
to begin with.

Construction: reuses the identical fractal-confirmed K=3 swing-point
detection from the already-tested triangle/wedge screens verbatim. A
double-top candidate = the two most recently confirmed swing highs are
within a 0.15%-of-price tolerance of each other (chosen fresh,
independently of any result, as a reasonable "approximately equal"
threshold for MNQ's own typical intraday price scale); the neckline =
the most recently confirmed swing low strictly BEFORE the second high's
own confirmation bar. The event fires on the first bar whose own close
breaks below (double top) or above (double bottom, the mirror) the
neckline. Forward 5/10/15-minute return signed onto the PREDICTED
reversal direction (down for double top, up for double bottom) --
positive means the classical reversal prediction is confirmed.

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
from mnq_converging_triangle_breakout_evidence_gathering import SWING_K, detect_swings
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth

TOLERANCE_PCT = 0.0015
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    closes = df["close"].to_numpy()
    n = len(df)
    is_swing_high, is_swing_low = detect_swings(df, swing_k=SWING_K)

    last2_high = [(np.nan, -1), (np.nan, -1)]  # (level, confirm_idx)
    last_low_before_second_high = np.nan
    last2_low = [(np.nan, -1), (np.nan, -1)]
    last_high_before_second_low = np.nan

    pattern_active_top = False
    pattern_active_bottom = False
    neckline_top, neckline_bottom = np.nan, np.nan
    breakout_dir = np.zeros(n, dtype=int)  # signed onto the PREDICTED REVERSAL direction

    for i in range(n):
        confirm_idx = i - SWING_K
        if confirm_idx >= 0:
            if is_swing_low[confirm_idx]:
                # this low is "before the second high" for any double-top forming AFTER it
                last_low_before_second_high = lows[confirm_idx]
                last2_low = [last2_low[1], (lows[confirm_idx], confirm_idx)]
            if is_swing_high[confirm_idx]:
                last_high_before_second_low = highs[confirm_idx]
                prev_low_level = last2_high[1][0]
                last2_high = [last2_high[1], (highs[confirm_idx], confirm_idx)]
                # a new confirmed high just arrived -- check double-top condition
                h_prev, h_cur = last2_high[0][0], last2_high[1][0]
                if not np.isnan(h_prev) and not np.isnan(h_cur) and not np.isnan(last_low_before_second_high):
                    if abs(h_cur - h_prev) / h_prev <= TOLERANCE_PCT:
                        pattern_active_top = True
                        neckline_top = last_low_before_second_high

        if confirm_idx >= 0 and is_swing_low[confirm_idx]:
            l_prev, l_cur = last2_low[0][0], last2_low[1][0]
            if not np.isnan(l_prev) and not np.isnan(l_cur) and not np.isnan(last_high_before_second_low):
                if abs(l_cur - l_prev) / l_prev <= TOLERANCE_PCT:
                    pattern_active_bottom = True
                    neckline_bottom = last_high_before_second_low

        if pattern_active_top:
            if closes[i] < neckline_top:
                breakout_dir[i] = -1  # predicted reversal direction = DOWN
                pattern_active_top = False
        if pattern_active_bottom:
            if closes[i] > neckline_bottom:
                breakout_dir[i] = 1  # predicted reversal direction = UP
                pattern_active_bottom = False

    df["breakout_dir"] = breakout_dir
    for h in FORWARD_HORIZONS_MIN:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["breakout_dir"]
    return df


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["breakout_dir"] != 0]
    print(f"  n double-top/bottom neckline-break events: {len(events):,} "
          f"({(events['breakout_dir'] == 1).sum():,} double-bottom, {(events['breakout_dir'] == -1).sum():,} double-top)")
    if len(events) < 30:
        print("  too few events, skipping")
        return
    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_signed_{h}m"
        signed = events[col].dropna().tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "REVERSAL CONFIRMED (classical prediction)" if res.point_estimate > 0 else "CONTINUATION (classical prediction contradicted)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Detecting double-top/double-bottom neckline-break events...")
    signal = build_signal(rth)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Classical double-top/double-bottom reversal pattern, genuinely distinct geometric condition")
    print("(approximate equality, not monotonic divergence/convergence) from the triangle/wedge screens.")


if __name__ == "__main__":
    main()
