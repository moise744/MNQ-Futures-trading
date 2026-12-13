"""XAU/USD track (RESEARCH_RULES.md v22.344+) -- the swing-break "retest and
hold" construction just tested on MNQ (v22.337, MARGINAL, decisively
CONTRADICTING the classic "break, retest, continue" belief in
development) -- applied fresh to XAU/USD. Built and parameterized
independently per Part I Sec 2/22's own cross-asset-independence
requirement, no assumption the MNQ result transfers.

Mechanism, named loser, both tested equally -- identical framing to the
MNQ screen: CONTINUATION account -- a level that gets pulled back to and
defended confirms genuine two-sided participation validating the break.
EXHAUSTION/REVERSAL account -- the retest itself reflects waning
momentum, and a level merely "holding" is not yet evidence the break
will resume.

Construction: NY-session-only 1-minute bars (build_ny_session, already-
established convention); reuses the identical generic detect_swings
fractal-confirmation logic (K=3) verbatim; tracks the single most
recently confirmed swing high/low (not the wedge's own two-boundary
tracking); a structural break fires on the first close beyond that
level; within a causal 10-bar window after a break, a retest-hold event
fires the first bar whose own low/high comes within tolerance of the
broken level without closing back through it. Forward return signed onto
CONTINUATION (matches the original break) and REVERSAL (against it).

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
RETEST_WINDOW_BARS = 10
TOLERANCE_FRAC = 0.05
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_break_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    highs = ny["high"].to_numpy()
    lows = ny["low"].to_numpy()
    closes = ny["close"].to_numpy()
    n = len(ny)
    is_swing_high, is_swing_low = detect_swings(ny, swing_k=SWING_K)

    last_high = np.full(n, np.nan)
    last_low = np.full(n, np.nan)
    cur_high, cur_low = np.nan, np.nan
    for i in range(n):
        confirm_idx = i - SWING_K
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                cur_high = highs[confirm_idx]
            if is_swing_low[confirm_idx]:
                cur_low = lows[confirm_idx]
        last_high[i] = cur_high
        last_low[i] = cur_low

    ny["last_swing_high"] = last_high
    ny["last_swing_low"] = last_low
    up_break = ny["close"].to_numpy() > last_high
    down_break = ny["close"].to_numpy() < last_low
    group_high = (ny["last_swing_high"] != ny["last_swing_high"].shift(1)).cumsum()
    group_low = (ny["last_swing_low"] != ny["last_swing_low"].shift(1)).cumsum()
    first_up = pd.Series(up_break, index=ny.index) & (pd.Series(up_break, index=ny.index).astype(int).groupby(group_high).cumsum() == 1)
    first_down = pd.Series(down_break, index=ny.index) & (pd.Series(down_break, index=ny.index).astype(int).groupby(group_low).cumsum() == 1)

    break_dir = np.zeros(n, dtype=int)
    break_dir[(first_up & ~ny["last_swing_high"].isna()).to_numpy()] = 1
    break_dir[(first_down & ~ny["last_swing_low"].isna()).to_numpy()] = -1
    ny["break_dir"] = break_dir
    return ny


def find_retest_hold_events(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    n = len(ny)
    dates = ny["trade_date"].to_numpy()
    high = ny["high"].to_numpy()
    low = ny["low"].to_numpy()
    close = ny["close"].to_numpy()
    break_dir = ny["break_dir"].to_numpy()
    last_high = ny["last_swing_high"].to_numpy()
    last_low = ny["last_swing_low"].to_numpy()

    retest_fire = np.zeros(n, dtype=bool)
    retest_dir = np.zeros(n, dtype=int)
    break_idx = np.where(break_dir != 0)[0]
    for i in break_idx:
        d = break_dir[i]
        level = last_high[i] if d == 1 else last_low[i]
        if np.isnan(level):
            continue
        dist = abs(close[i] - level)
        if dist <= 0:
            continue
        tol = max(dist * TOLERANCE_FRAC, 0.05)
        found = False
        for j in range(i + 1, min(i + 1 + RETEST_WINDOW_BARS, n)):
            if dates[j] != dates[i]:
                break
            if d == 1:
                if low[j] <= level + tol and close[j] > level:
                    retest_fire[j] = True
                    retest_dir[j] = 1
                    found = True
                    break
                if close[j] <= level:
                    break
            else:
                if high[j] >= level - tol and close[j] < level:
                    retest_fire[j] = True
                    retest_dir[j] = -1
                    found = True
                    break
                if close[j] >= level:
                    break
        if not found:
            continue

    ny["retest_fire"] = retest_fire
    ny["retest_dir"] = retest_dir
    log_close = np.log(ny["close"])
    for h in FORWARD_HORIZONS_MIN:
        ny[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return ny


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["retest_fire"] & (block["retest_dir"] != 0)]
    print(f"  n retest-hold events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (matches original break)", 1), ("REVERSAL (against original break)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["retest_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Building swing-structure-break signal and retest-hold events...")
    sig = build_break_signal(ny)
    sig = find_retest_hold_events(sig)
    n_events = int(sig["retest_fire"].sum())
    print(f"Total retest-hold events (2020-2025): {n_events:,}")

    run_block(sig, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(sig, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The classic 'break, retest, continue' pattern, just tested on MNQ (v22.337, MARGINAL,")
    print("decisively contradicting continuation) -- does the same shape hold on XAU/USD?")


if __name__ == "__main__":
    main()
