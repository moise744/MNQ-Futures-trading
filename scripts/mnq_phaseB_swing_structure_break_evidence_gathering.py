"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase B, first
screen: swing-structure break. The program's first Phase B (market
structure) candidate, following Phase A's own five-screen manual round
(all closed, none surviving validation; see the four
MNQ_OHLC_PHASEA_*_EVIDENCE_GATHERING.md reports).

Genuinely distinct from every Phase A screen: uses FRACTAL-CONFIRMED
LOCAL SWING POINTS (a bar whose own high/low is more extreme than K bars
on both sides), not a rolling max/min window (Phase A screen 4) or a
fixed two-point-per-day session level (Phase A screen 5). Crucially,
confirmation itself has a built-in lag -- a swing point is only KNOWN
once K bars have passed after it without being exceeded, which is
handled explicitly to avoid lookahead (the swing point is usable
information starting only at its own confirmation bar, never earlier).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: a bar at index i is a CANDIDATE swing high if its own high
is strictly greater than the highs of the K bars immediately before AND
after it (K=3); it becomes CONFIRMED, and therefore usable, only at bar
i+K (once all K confirming bars are known -- no lookahead). Swing lows
are the mirror image on lows. At each bar, the most recently CONFIRMED
swing low is tracked; a STRUCTURAL BREAK occurs on the first bar whose
own close falls below that most-recent confirmed swing low (a "break of
structure" to the downside) or above the most recent confirmed swing
high (upside). Forward 5/10/15-minute return signed onto the break's own
direction.

Mechanism, named loser (Part II Sec II.6): a confirmed swing point is a
level market participants can observe and reference (an even more
locally-relevant analogue of Phase A's own prior-day-level mechanism).
BREAK-CONTINUATION: a break signals the prevailing local structure has
genuinely shifted, with participants still positioned for the old
structure (e.g. countertrend traders buying a broken swing low expecting
support) the losing counterparty. BREAK-FAILURE/RECLAIM: a swing break
is a common stop-hunt/liquidity-grab pattern that reverts, with breakout
chasers the losing counterparty. Both tested, neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
SWING_K = 3
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(df: pd.DataFrame, swing_k: int = SWING_K) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    n = len(df)

    # Fractal swing-point detection: candidate at i, CONFIRMED (and thus usable) only at i+swing_k.
    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        window_h = highs[i - swing_k:i + swing_k + 1]
        if highs[i] == window_h.max() and (highs[i] > highs[i - swing_k:i]).all() and (highs[i] > highs[i + 1:i + swing_k + 1]).all():
            is_swing_high[i] = True
        window_l = lows[i - swing_k:i + swing_k + 1]
        if lows[i] == window_l.min() and (lows[i] < lows[i - swing_k:i]).all() and (lows[i] < lows[i + 1:i + swing_k + 1]).all():
            is_swing_low[i] = True

    # Track the most recently CONFIRMED swing high/low level available AT each bar (confirmation
    # lag: a swing at index i is only available starting at bar i+swing_k, never earlier).
    last_confirmed_swing_high = np.full(n, np.nan)
    last_confirmed_swing_low = np.full(n, np.nan)
    cur_high, cur_low = np.nan, np.nan
    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                cur_high = highs[confirm_idx]
            if is_swing_low[confirm_idx]:
                cur_low = lows[confirm_idx]
        last_confirmed_swing_high[i] = cur_high
        last_confirmed_swing_low[i] = cur_low

    df["last_swing_high"] = last_confirmed_swing_high
    df["last_swing_low"] = last_confirmed_swing_low

    up_break_bar = df["close"] > df["last_swing_high"]
    down_break_bar = df["close"] < df["last_swing_low"]

    # First break of the CURRENT confirmed level only (re-arms once the level itself updates to a
    # new confirmed swing point). A fresh group starts each time the tracked level itself changes;
    # within a group, only the first bar where the break condition is true counts.
    group_high = (df["last_swing_high"] != df["last_swing_high"].shift(1)).cumsum()
    group_low = (df["last_swing_low"] != df["last_swing_low"].shift(1)).cumsum()
    first_up_break = up_break_bar & (up_break_bar.astype(int).groupby(group_high).cumsum() == 1)
    first_down_break = down_break_bar & (down_break_bar.astype(int).groupby(group_low).cumsum() == 1)

    df["break_dir"] = 0
    df.loc[first_up_break & df["last_swing_high"].notna(), "break_dir"] = 1
    df.loc[first_down_break & df["last_swing_low"].notna(), "break_dir"] = -1

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["break_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = df[df["break_dir"] != 0]
    print(f"\n  --- swing-structure breaks (up+down pooled, n={len(break_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS break direction (continuation)" if res.point_estimate > 0 else "CONTRADICTS break direction (reclaim/fade)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"Swing-K={SWING_K}. Up-breaks: {n_up:,}  Down-breaks: {n_down:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same horizon.")


if __name__ == "__main__":
    main()
