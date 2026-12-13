"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.73+) --
a genuinely fresh conditioning variable applied to the already-studied
swing-structure-break mechanism (Phase B screen 1, v19.6/v19.7/v19.8,
MARGINAL after its own year-by-year downgrade): the AGE of the broken
level -- how many bars have elapsed since the swing point being broken
was itself confirmed -- never tested as a conditioning variable on this
candidate before.

Not a rescue of the already-closed v19.6 pooled result (Part I Sec 12):
age is a genuinely new dimension, independently motivated below, applied
to the identical frozen break-detection logic reused verbatim.

Mechanism, named loser (Part II Sec II.6): a FRESH-level account -- a
just-confirmed swing point reflects the market's own current, still-
relevant understanding of where a reversal recently occurred, carrying
more genuine reaction weight when retested soon after; an aged, long-
standing level may have already been "priced out" of most participants'
own active attention, carrying less weight when finally broken (implying
OLDER levels give way more easily -- CONTINUATION-leaning). Alternatively,
an OLDER level that has survived many bars without being broken may
represent a more heavily tested, more significant level (more resting
orders accumulated at/near it over time), so its eventual break might
represent a more decisive capitulation, and hence stronger continuation
-- or conversely, more institutional memory could mean a stronger
defense/bounce when finally tested. Multiple accounts are plausible;
this screen tests only whether AGE discriminates the outcome, not which
specific story is correct.

Construction: RTH-only, pure OHLC. Reuses the identical K=3 fractal
swing-point detector and first-break-of-current-level logic verbatim
from Phase B screen 1; adds the AGE (in bars) of the broken level at the
moment of the break (bar index of break minus bar index of the swing's
own confirmation); age split into terciles WITHIN each block separately.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

SWING_K = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame, swing_k: int = SWING_K) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    n = len(df)

    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        wh = highs[i - swing_k:i + swing_k + 1]
        if highs[i] == wh.max() and (highs[i] > highs[i - swing_k:i]).all() and (highs[i] > highs[i + 1:i + swing_k + 1]).all():
            is_swing_high[i] = True
        wl = lows[i - swing_k:i + swing_k + 1]
        if lows[i] == wl.min() and (lows[i] < lows[i - swing_k:i]).all() and (lows[i] < lows[i + 1:i + swing_k + 1]).all():
            is_swing_low[i] = True

    last_high = np.full(n, np.nan)
    last_low = np.full(n, np.nan)
    high_confirm_idx = np.full(n, -1, dtype=np.int64)
    low_confirm_idx = np.full(n, -1, dtype=np.int64)
    cur_high, cur_low = np.nan, np.nan
    cur_high_idx, cur_low_idx = -1, -1
    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                cur_high = highs[confirm_idx]
                cur_high_idx = confirm_idx
            if is_swing_low[confirm_idx]:
                cur_low = lows[confirm_idx]
                cur_low_idx = confirm_idx
        last_high[i] = cur_high
        last_low[i] = cur_low
        high_confirm_idx[i] = cur_high_idx
        low_confirm_idx[i] = cur_low_idx

    df["last_swing_high"] = last_high
    df["last_swing_low"] = last_low
    df["high_confirm_idx"] = high_confirm_idx
    df["low_confirm_idx"] = low_confirm_idx

    up_break_bar = df["close"] > df["last_swing_high"]
    down_break_bar = df["close"] < df["last_swing_low"]

    group_high = (df["last_swing_high"] != df["last_swing_high"].shift(1)).cumsum()
    group_low = (df["last_swing_low"] != df["last_swing_low"].shift(1)).cumsum()
    first_up_break = up_break_bar & (up_break_bar.astype(int).groupby(group_high).cumsum() == 1)
    first_down_break = down_break_bar & (down_break_bar.astype(int).groupby(group_low).cumsum() == 1)

    df["break_dir"] = 0
    df.loc[first_up_break & df["last_swing_high"].notna(), "break_dir"] = 1
    df.loc[first_down_break & df["last_swing_low"].notna(), "break_dir"] = -1

    bar_idx = np.arange(n)
    df["level_age"] = np.where(
        df["break_dir"] == 1, bar_idx - df["high_confirm_idx"],
        np.where(df["break_dir"] == -1, bar_idx - df["low_confirm_idx"], np.nan),
    )

    for h in FORWARD_HORIZONS_MIN:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["break_dir"]
    return df


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index >= pd.Timestamp(start, tz=df.index.tz)) & (df.index <= pd.Timestamp(end, tz=df.index.tz))]
    marked = build_signal(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n break events: {len(events):,}")

    events["age_tercile"] = pd.qcut(events["level_age"], 3, labels=["young", "medium", "old"], duplicates="drop")
    for tercile in ["young", "old"]:
        sub = events[events["age_tercile"] == tercile]
        print(f"  -- {tercile.upper()} tercile (median age {sub['level_age'].median():.0f} bars, n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            signed = sub[f"fwd_ret_signed_{h}m"].dropna()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "RECLAIM/FADE" if res.point_estimate < 0 else "CONTINUATION"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Conditions the already-studied swing-break mechanism (v19.6) on level AGE -- a genuinely new")
    print("dimension, not previously tested on this candidate.")


if __name__ == "__main__":
    main()
