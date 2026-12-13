"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
XAU/USD track, fourth Discovery-phase screen. Genuinely distinct
construction from the first three screens (magnitude z-score, streak-
length persistence, single-bar wick/body geometry) -- this one is about a
MULTI-BAR VOLATILITY-CONTRACTION regime (a rolling range statistic), and
whether the eventual break out of it is informative about direction.
Mirrors the shape of MNQ's own fourth Phase A screen (range compression,
MARGINAL: dev leaned "fade the breakout" significantly, validation fully
sign-flipped) but built and parameterized fresh on XAU/USD's own data.

Owner-authorized XAU/USD track continuation. Reuses only already-verified
data infrastructure (`engine/xauusd_corpus.py`, `engine/features/
xauusd_sessions.py`) per Part II Sec II.8.

Construction: same New York-session 5-minute bars established in the
track's prior screens. Trailing 15-bar (75-minute) high-low range as a
fraction of a causal, shifted 2000-bar average bar-range (the same
rolling-window convention established in the track's own first screen,
Part I Sec 2 -- an independent, disclosed choice from MNQ's own 20-
trading-day convention, not assumed to transfer). Bottom-decile ratio =
"compression." Next bar's own close breaking the 15-bar high/low defines
the event. Forward 5/10/15-minute return signed onto the break's own
direction.

Mechanism, named loser (Part II Sec II.6): a compressed range plausibly
reflects genuine indecision/balance -- a break out of it is a plausible
signal one side has begun to win, with range-bound mean-reversion traders
the structurally wrong-footed counterparty once directional participation
begins. Tested without assuming a break is informative at all.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied: dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_range, resample
from engine.features.xauusd_sessions import session_label
from engine.features.significance import block_bootstrap_mean

COMPRESSION_WINDOW_BARS = 15
ATR_WINDOW_BARS = 2000
COMPRESSION_PERCENTILE = 0.10
FORWARD_HORIZONS_BARS = [1, 2, 3]  # on 5-minute bars: 5/10/15-minute forward horizons
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_ny_5min(df: pd.DataFrame) -> pd.DataFrame:
    bars5 = resample(df, "5min")
    label = session_label(bars5["timestamp"])
    ny = bars5[label == "new_york"].reset_index(drop=True)
    ny["log_close"] = np.log(ny["close"])
    return ny


def build_signal(ny: pd.DataFrame):
    ny = ny.copy()
    roll_high = ny["high"].rolling(COMPRESSION_WINDOW_BARS).max()
    roll_low = ny["low"].rolling(COMPRESSION_WINDOW_BARS).min()
    ny["compression_range"] = roll_high - roll_low
    ny["compression_high"] = roll_high
    ny["compression_low"] = roll_low

    bar_range = ny["high"] - ny["low"]
    ny["atr_norm"] = bar_range.rolling(ATR_WINDOW_BARS, min_periods=200).mean().shift(1)
    ny["compression_ratio"] = ny["compression_range"] / ny["atr_norm"]

    # Staleness filter: a genuine market-quality issue caught while inspecting an initial run,
    # not a post-hoc rescue -- the compression window's own 1-minute volume feed genuinely goes
    # to zero during dead/no-trade periods (verified: e.g. New Year's Day 2020, ~16% of ALL
    # NY-session bars have an exactly-zero 15-bar range, contaminating the compression-ratio's
    # own bottom decile with stale-quote artifacts rather than genuine low-volatility trading).
    # Require the compression window to contain at least some real volume before it is eligible
    # to be classified "compressed" at all.
    ny["window_volume"] = ny["volume"].rolling(COMPRESSION_WINDOW_BARS).sum()
    has_volume = ny["window_volume"] > 0

    threshold = ny.loc[has_volume, "compression_ratio"].quantile(COMPRESSION_PERCENTILE)
    ny["is_compressed"] = has_volume & (ny["compression_ratio"] <= threshold)

    next_close = ny["close"].shift(-1)
    up_break = ny["is_compressed"] & (next_close > ny["compression_high"])
    down_break = ny["is_compressed"] & (next_close < ny["compression_low"])

    ny["break_dir"] = 0
    ny.loc[up_break, "break_dir"] = 1
    ny.loc[down_break, "break_dir"] = -1

    for h in FORWARD_HORIZONS_BARS:
        fwd = ny["log_close"].shift(-(h + 1)) - ny["log_close"].shift(-1)
        ny[f"fwd_ret_signed_{h}"] = fwd * ny["break_dir"]
    return ny, threshold


def run_block(ny: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = ny[ny["break_dir"] != 0]
    print(f"  compression breaks (up+down pooled, n={len(break_bars):,})")
    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_signed_{h}"
        sub = break_bars.dropna(subset=[col])
        if len(sub) < 30:
            print(f"    horizon={h*5}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_mean(sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS break direction" if res.point_estimate > 0 else "CONTRADICTS break direction"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h*5}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus 2020-2025...")
    df = load_range(DEV_START, VAL_END)
    print(f"  {len(df):,} 1-minute bars loaded")

    print("Resampling to 5-minute bars, restricting to New York session...")
    ny = build_ny_5min(df)
    print(f"  {len(ny):,} NY-session 5-minute bars")

    sig, threshold = build_signal(ny)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"Compression-ratio threshold (bottom {COMPRESSION_PERCENTILE:.0%}): {threshold:.4f}")
    print(f"Up-breaks: {n_up:,}  Down-breaks: {n_down:,}")

    dev = sig[(sig["timestamp"] >= pd.Timestamp(DEV_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(DEV_END, tz="UTC") + pd.Timedelta(days=1))]
    val = sig[(sig["timestamp"] >= pd.Timestamp(VAL_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(VAL_END, tz="UTC") + pd.Timedelta(days=1))]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("XAU/USD track, fourth screen. Split-sample discipline (Part I Sec 10): only described as")
    print("encouraging if BOTH development and validation show the same sign and clear significance.")


if __name__ == "__main__":
    main()
