"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
XAU/USD track, second Discovery-phase screen. Genuinely distinct
construction from the first screen (extreme-move MAGNITUDE z-score,
MARGINAL): consecutive same-direction bar PERSISTENCE COUNT, mirroring the
shape of MNQ's own second Phase A screen but built and parameterized fresh
on XAU/USD's own data (Part I Sec 2/25's own independence requirement --
nothing assumed to transfer).

Owner-authorized continuation of the XAU/USD track (explicit confirmation
via AskUserQuestion, same session as the v20.8 self-correction) -- not a
resumption of the archived, frozen FX/gold macro-causal-model ledger.
Reuses only already-verified data infrastructure (`engine/xauusd_corpus.py`,
`engine/features/xauusd_sessions.py`) per Part II Sec II.8.

Construction: same New York-session 5-minute bars established in the
track's own first screen (a stated, disclosed convention, not re-derived).
Consecutive same-direction 5-minute bar count (a "streak" of N up-bars or
N down-bars, N in {3, 4, 5} -- 15/20/25 minutes of wall-clock persistence,
a disclosed, independently-chosen unit from MNQ's own 1-minute-bar
convention, not assumed to transfer). Forward 5/10/15-minute return
(1/2/3 bars on the 5-minute series) signed onto the streak's own direction.

Mechanism, named loser (Part II Sec II.6): the same two competing
mechanisms tested on every streak screen this program has run -- MOMENTUM
PERSISTENCE (genuine order-flow imbalance, underreacted to by slower
participants) vs. SHORT-TERM EXHAUSTION (forced/urgent flow running out of
counterparties, late momentum-chasers the losing side on reversal).
Neither assumed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, Part III, 0/60 used). Split-sample discipline (Part I Sec 10)
applied: dev 2020-2022, validation 2023-2025.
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

STREAK_LENGTHS = [3, 4, 5]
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


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["bar_dir"] = np.sign(ny["close"] - ny["open"])

    streak = np.zeros(len(ny), dtype=int)
    cur_dir = ny["bar_dir"].to_numpy()
    for i in range(len(ny)):
        if i == 0 or cur_dir[i] == 0 or cur_dir[i] != cur_dir[i - 1]:
            streak[i] = 1 if cur_dir[i] != 0 else 0
        else:
            streak[i] = streak[i - 1] + 1
    ny["streak_len"] = streak
    ny["streak_dir"] = ny["bar_dir"]

    for h in FORWARD_HORIZONS_BARS:
        fwd = ny["log_close"].shift(-h) - ny["log_close"]
        ny[f"fwd_ret_signed_{h}"] = fwd * ny["streak_dir"]
    return ny


def run_block(ny: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    for n in STREAK_LENGTHS:
        streak_bars = ny[ny["streak_len"] == n]
        print(f"\n  --- streak length = {n} bars ({n*5}min, n={len(streak_bars):,}) ---")
        for h in FORWARD_HORIZONS_BARS:
            col = f"fwd_ret_signed_{h}"
            sub = streak_bars.dropna(subset=[col])
            if len(sub) < 30:
                print(f"    horizon={h*5}m: too few obs (n={len(sub)}), skipping")
                continue
            res = block_bootstrap_mean(sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONTINUATION-leaning" if res.point_estimate > 0 else "REVERSAL-leaning"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h*5}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
                  f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus 2020-2025...")
    df = load_range(DEV_START, VAL_END)
    print(f"  {len(df):,} 1-minute bars loaded, {df['timestamp'].min()} .. {df['timestamp'].max()}")

    print("Resampling to 5-minute bars, restricting to New York session...")
    ny = build_ny_5min(df)
    print(f"  {len(ny):,} NY-session 5-minute bars")

    sig = build_signal(ny)

    dev = sig[(sig["timestamp"] >= pd.Timestamp(DEV_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(DEV_END, tz="UTC") + pd.Timedelta(days=1))]
    val = sig[(sig["timestamp"] >= pd.Timestamp(VAL_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(VAL_END, tz="UTC") + pd.Timedelta(days=1))]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("XAU/USD track, second screen. Split-sample discipline (Part I Sec 10): only described as")
    print("encouraging if BOTH development and validation show the same sign and clear significance")
    print("at the same streak length and horizon.")


if __name__ == "__main__":
    main()
