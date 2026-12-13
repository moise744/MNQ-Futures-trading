"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase B, third
screen: reclaim after a swing-structure break. Genuinely distinct from
both prior Phase B screens -- screen 1 tested the break event itself
(does breaking a confirmed swing level predict direction); screen 2
tested the broader trend-state transition. This screen tests a specific,
different downstream event: after a level is broken, does price then
RECLAIMING that same level (crossing back through it) carry its own
distinct directional information, separate from the break's own signal.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start, AND, per this
session's own relearned lesson on the swing-structure-break candidate, a
year-by-year replication check will be run before any promising
dev/validation-passing result here is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: reusing the same fractal-confirmed swing-point break
detection (K=3) as Phase B screen 1. After a confirmed break (say, an
up-break through the last confirmed swing high), track whether price
subsequently closes back BELOW that same broken level within the next 30
bars (a "reclaim" -- the break failed and the old level is reasserting
itself) before the level itself updates to a new confirmed swing point.
Reclaim bars are the event of interest here (not the original break).
Forward 5/10/15-minute return signed onto the reclaim's own implied
direction (a reclaim of a broken swing high implies further downside; a
reclaim of a broken swing low implies further upside).

Mechanism, named loser (Part II Sec II.6): a reclaim is a more advanced
stage of the same stop-hunt/liquidity-grab story tested in screen 1 --
if a break was a trap, participants who entered on the break itself
(believing it to be genuine) are now underwater once price reclaims the
level, and are a structurally forced/slow counterparty as they exit.
CONTINUATION (the reclaim itself is also noise, and price resumes the
original break's own direction) vs. RECLAIM-CONFIRMS-FAILURE (the
reclaim is the real signal, and price continues in the reclaim's own
direction, away from the failed breakout). Both tested, neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import SWING_K, to_rth

FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30
RECLAIM_WINDOW = 30  # bars within which a reclaim must occur to count, following a break

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame, swing_k: int = SWING_K) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    closes = df["close"].to_numpy()
    n = len(df)

    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        if highs[i] > highs[i - swing_k:i].max(initial=-np.inf) and highs[i] > highs[i + 1:i + swing_k + 1].max(initial=-np.inf):
            is_swing_high[i] = True
        if lows[i] < lows[i - swing_k:i].min(initial=np.inf) and lows[i] < lows[i + 1:i + swing_k + 1].min(initial=np.inf):
            is_swing_low[i] = True

    last_swing_high = np.full(n, np.nan)
    last_swing_low = np.full(n, np.nan)
    cur_high, cur_low = np.nan, np.nan
    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                cur_high = highs[confirm_idx]
            if is_swing_low[confirm_idx]:
                cur_low = lows[confirm_idx]
        last_swing_high[i] = cur_high
        last_swing_low[i] = cur_low

    df["last_swing_high"] = last_swing_high
    df["last_swing_low"] = last_swing_low

    up_break_bar = df["close"] > df["last_swing_high"]
    down_break_bar = df["close"] < df["last_swing_low"]
    group_high = (df["last_swing_high"] != df["last_swing_high"].shift(1)).cumsum()
    group_low = (df["last_swing_low"] != df["last_swing_low"].shift(1)).cumsum()
    first_up_break = up_break_bar & (up_break_bar.astype(int).groupby(group_high).cumsum() == 1)
    first_down_break = down_break_bar & (down_break_bar.astype(int).groupby(group_low).cumsum() == 1)

    up_break_idx = np.flatnonzero(first_up_break.to_numpy() & df["last_swing_high"].notna().to_numpy())
    down_break_idx = np.flatnonzero(first_down_break.to_numpy() & df["last_swing_low"].notna().to_numpy())

    reclaim_dir = np.zeros(n, dtype=int)

    # After an up-break at index b (level = last_swing_high[b]), a reclaim is the first subsequent
    # bar, within RECLAIM_WINDOW bars and before the level itself updates, whose close falls back
    # BELOW that same broken level.
    for b in up_break_idx:
        level = last_swing_high[b]
        end = min(b + 1 + RECLAIM_WINDOW, n)
        for j in range(b + 1, end):
            if last_swing_high[j] != level:
                break  # the tracked level itself updated -- this break's own reclaim window ends
            if closes[j] < level:
                reclaim_dir[j] = -1  # reclaim of a broken swing high implies further downside
                break

    for b in down_break_idx:
        level = last_swing_low[b]
        end = min(b + 1 + RECLAIM_WINDOW, n)
        for j in range(b + 1, end):
            if last_swing_low[j] != level:
                break
            if closes[j] > level:
                reclaim_dir[j] = 1  # reclaim of a broken swing low implies further upside
                break

    df["reclaim_dir"] = reclaim_dir

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["reclaim_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    reclaim_bars = df[df["reclaim_dir"] != 0]
    print(f"\n  --- reclaims (up+down pooled, n={len(reclaim_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = reclaim_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS reclaim direction" if res.point_estimate > 0 else "CONTRADICTS reclaim (resumes original break)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_up = (sig["reclaim_dir"] == 1).sum()
    n_down = (sig["reclaim_dir"] == -1).sum()
    print(f"Reclaims-of-broken-low (implies up): {n_up:,}  Reclaims-of-broken-high (implies down): {n_down:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same horizon --")
    print("and, per this session's own relearned lesson, checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
