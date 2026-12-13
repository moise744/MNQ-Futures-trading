"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
XAU/USD track, third Discovery-phase screen. Genuinely distinct
construction from the first two screens (magnitude z-score, streak-length
persistence) -- this one is about a SINGLE bar's own intrabar geometry
(wick vs. body proportion of its own range), not a rolling statistic over
several bars. Mirrors the shape of MNQ's own third Phase A screen
(rejection candle, a clean NULL) but built and parameterized fresh on
XAU/USD's own data (Part I Sec 2/25's own independence requirement).

Owner-authorized XAU/USD track continuation (explicit "Continue XAU/USD
track" via AskUserQuestion). Reuses only already-verified data
infrastructure (`engine/xauusd_corpus.py`, `engine/features/
xauusd_sessions.py`) per Part II Sec II.8.

Construction: same New York-session 5-minute bars established in the
track's own first two screens. For each bar with nonzero range, compute
lower-wick/upper-wick/body proportions. A "bullish rejection" bar has a
long lower wick and small body; "bearish rejection" is the mirror image.
Forward 5/10/15-minute return (1/2/3 bars) signed onto the rejection's own
implied direction.

Mechanism, named loser (Part II Sec II.6): a rejection candle is a
plausible signature of a failed aggressive push -- traders who entered in
the direction of the wick (chasing the intrabar extreme) are underwater
and a structurally forced/slow counterparty once the bar closes against
them. Tests whether price genuinely continues in the rejection's own
direction vs. no effect (the wick was noise), neither assumed.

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

LOWER_WICK_RATIO = 0.6
BODY_RATIO_MAX = 0.3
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
    rng = ny["high"] - ny["low"]
    body = (ny["close"] - ny["open"]).abs()
    upper_wick = ny["high"] - ny[["close", "open"]].max(axis=1)
    lower_wick = ny[["close", "open"]].min(axis=1) - ny["low"]

    valid = rng > 0
    lower_wick_ratio = pd.Series(np.nan, index=ny.index)
    upper_wick_ratio = pd.Series(np.nan, index=ny.index)
    body_ratio = pd.Series(np.nan, index=ny.index)
    lower_wick_ratio[valid] = lower_wick[valid] / rng[valid]
    upper_wick_ratio[valid] = upper_wick[valid] / rng[valid]
    body_ratio[valid] = body[valid] / rng[valid]

    bullish_rejection = valid & (lower_wick_ratio >= LOWER_WICK_RATIO) & (body_ratio <= BODY_RATIO_MAX)
    bearish_rejection = valid & (upper_wick_ratio >= LOWER_WICK_RATIO) & (body_ratio <= BODY_RATIO_MAX)

    ny["rejection_dir"] = 0
    ny.loc[bullish_rejection, "rejection_dir"] = 1
    ny.loc[bearish_rejection, "rejection_dir"] = -1

    for h in FORWARD_HORIZONS_BARS:
        fwd = ny["log_close"].shift(-h) - ny["log_close"]
        ny[f"fwd_ret_signed_{h}"] = fwd * ny["rejection_dir"]
    return ny


def run_block(ny: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    rejection_bars = ny[ny["rejection_dir"] != 0]
    print(f"  rejection bars (bullish+bearish pooled, n={len(rejection_bars):,})")
    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_signed_{h}"
        sub = rejection_bars.dropna(subset=[col])
        if len(sub) < 30:
            print(f"    horizon={h*5}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_mean(sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS rejection direction" if res.point_estimate > 0 else "CONTRADICTS rejection direction"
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

    sig = build_signal(ny)
    n_bull = (sig["rejection_dir"] == 1).sum()
    n_bear = (sig["rejection_dir"] == -1).sum()
    print(f"Bullish rejection bars: {n_bull:,}  Bearish rejection bars: {n_bear:,}")

    dev = sig[(sig["timestamp"] >= pd.Timestamp(DEV_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(DEV_END, tz="UTC") + pd.Timedelta(days=1))]
    val = sig[(sig["timestamp"] >= pd.Timestamp(VAL_START, tz="UTC")) & (sig["timestamp"] <= pd.Timestamp(VAL_END, tz="UTC") + pd.Timedelta(days=1))]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("XAU/USD track, third screen. Split-sample discipline (Part I Sec 10): only described as")
    print("encouraging if BOTH development and validation show the same sign and clear significance.")


if __name__ == "__main__":
    main()
