"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase A, fourth
screen: range compression followed by a directional break. Genuinely
distinct from the first three screens (magnitude z-score, streak-length
persistence, single-bar wick/body geometry) -- this one is about a
MULTI-BAR VOLATILITY-CONTRACTION regime (a rolling range statistic), and
whether the eventual break out of it is informative about direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each RTH minute bar, compute the trailing N-bar (N=15)
high-low range as a fraction of the bar's own causal trailing 20-day
average true range (no lookahead -- uses only bars up to and including
the current one, and the ATR normalizer is itself shifted so the current
bar never contributes to its own baseline). "Compression" = bottom decile
of this ratio's own historical distribution (the trailing range is
unusually narrow relative to normal). Among compression bars, identify
which direction the NEXT bar's own close breaks the compression range in
(above the N-bar high = up-break, below the N-bar low = down-break;
inside-range next bars are excluded). Forward 5/10/15-minute return
signed onto the break's own direction.

Mechanism, named loser (Part II Sec II.6): a compressed range plausibly
reflects genuine indecision/balance -- a break out of it, in either
direction, is a plausible signal that one side has begun to win, with
participants still positioned for continued balance (e.g. range-bound
mean-reversion traders) the structurally slow/wrong-footed counterparty
once directional participation begins. Tests this without assuming a
break is informative at all -- a break could equally be noise at the
edge of a arbitrary-looking range.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
COMPRESSION_WINDOW = 15
ATR_WINDOW_MINUTES = 20 * 390
COMPRESSION_PERCENTILE = 0.10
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

    # Trailing N-bar range (inclusive of the current bar -- known at the current bar's own close).
    roll_high = df["high"].rolling(COMPRESSION_WINDOW).max()
    roll_low = df["low"].rolling(COMPRESSION_WINDOW).min()
    df["compression_range"] = roll_high - roll_low
    df["compression_high"] = roll_high
    df["compression_low"] = roll_low

    # Causal ATR-style normalizer: trailing 20-day average 1-bar range, SHIFTED so the current bar
    # never contributes to its own baseline (no lookahead).
    bar_range = df["high"] - df["low"]
    df["atr_norm"] = bar_range.rolling(ATR_WINDOW_MINUTES).mean().shift(1)

    df["compression_ratio"] = df["compression_range"] / df["atr_norm"]

    threshold = df["compression_ratio"].quantile(COMPRESSION_PERCENTILE)
    df["is_compressed"] = df["compression_ratio"] <= threshold

    # Next bar's own close relative to the compression range established as of THIS bar (no
    # lookahead: the range is known at this bar's close, the break is observed on the next bar).
    next_close = df["close"].shift(-1)
    up_break = df["is_compressed"] & (next_close > df["compression_high"])
    down_break = df["is_compressed"] & (next_close < df["compression_low"])

    df["break_dir"] = 0
    df.loc[up_break, "break_dir"] = 1
    df.loc[down_break, "break_dir"] = -1

    # Forward horizon measured from the BREAK bar (t+1), consistent with the break itself being
    # observed at t+1's own close.
    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-(h + 1)) - df["log_close"].shift(-1)
        df[f"fwd_ret_signed_{h}m"] = fwd * df["break_dir"]
    return df, threshold


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = df[df["break_dir"] != 0]
    print(f"\n  --- compression breaks (up+down pooled, n={len(break_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS break direction" if res.point_estimate > 0 else "CONTRADICTS break direction"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig, threshold = build_signal(rth)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"Compression-ratio threshold (bottom {COMPRESSION_PERCENTILE:.0%}): {threshold:.4f}")
    print(f"Up-breaks: {n_up:,}  Down-breaks: {n_down:,}")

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
