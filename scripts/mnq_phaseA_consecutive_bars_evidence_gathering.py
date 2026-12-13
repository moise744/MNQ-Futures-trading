"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase A, second
screen: consecutive same-direction bars. Genuinely distinct construction
from the first screen (extreme-move-magnitude z-score) -- this one is
about directional PERSISTENCE COUNT, not the size of any single move.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start.

Data scope (Part I Sec 3): pure OHLC only, RTH session only, matching the
program's own intraday-only deployment requirement. No volume.

Construction: for each RTH minute bar, count the number of immediately
preceding consecutive same-direction 1-minute closes (a "streak" of N
up-closes or N down-closes, N in {3, 4, 5}). Compare the forward 5/10/15-
minute return following a streak's own last bar against all other
(non-streak) bars, using the SIGNED streak direction (a positive streak
predicts a positive or negative forward return; sign flipped for down-
streaks so all streaks are pooled onto a common "same direction as the
streak" scale before testing).

Mechanism, named loser (Part II Sec II.6): tests both of two competing,
plausible mechanisms without assuming either (Part I Sec 11's own
requirement) -- MOMENTUM PERSISTENCE (a genuine order-flow imbalance,
underreacted to by slower participants who are the losing counterparty to
continuation) vs. SHORT-TERM EXHAUSTION (a streak represents a forced or
urgent flow that runs out of counterparties to trade against, with late
momentum-chasers the losing counterparty to reversal).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
STREAK_LENGTHS = [3, 4, 5]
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


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    df["bar_dir"] = np.sign(df["close"] - df["open"])  # +1 up bar, -1 down bar, 0 flat

    # Causal running streak length in the CURRENT direction, using only bars up to and including
    # the current one -- no lookahead. A streak resets to 1 whenever direction changes or is flat.
    streak = np.zeros(len(df), dtype=int)
    cur_dir = df["bar_dir"].to_numpy()
    for i in range(len(df)):
        if i == 0 or cur_dir[i] == 0 or cur_dir[i] != cur_dir[i - 1]:
            streak[i] = 1 if cur_dir[i] != 0 else 0
        else:
            streak[i] = streak[i - 1] + 1
    df["streak_len"] = streak
    df["streak_dir"] = df["bar_dir"]

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        # Signed onto the streak's own direction: a positive value means "continuation," negative
        # means "reversal," regardless of whether the streak itself was up or down.
        df[f"fwd_ret_signed_{h}m"] = fwd * df["streak_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    for n in STREAK_LENGTHS:
        streak_bars = df[df["streak_len"] == n]
        print(f"\n  --- streak length = {n} bars (n={len(streak_bars):,}) ---")
        for h in FORWARD_HORIZONS:
            sub = streak_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
            if len(sub) < 30:
                print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
                continue
            ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
            # One-sample test: is the mean signed-forward-return significantly different from zero?
            res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONTINUATION-leaning" if res.point_estimate > 0 else "REVERSAL-leaning"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
                  f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same streak")
    print("length and horizon.")


if __name__ == "__main__":
    main()
