"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase A, third
screen: rejection ("pin bar") candle structure. Genuinely distinct
construction from the first two screens (magnitude z-score, streak-length
persistence) -- this one is about a SINGLE bar's own intrabar geometry
(the proportion of its range spent on a wick vs. a body), not a rolling
statistic over several bars.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each RTH minute bar with nonzero range, compute the
lower-wick, upper-wick, and body proportions of its own total high-low
range. A "bullish rejection" bar has a long lower wick and a small body
(price pushed down intrabar, then aggressively bought back up before the
close) -- a "bearish rejection" bar is the mirror image. Forward
5/10/15-minute return is SIGNED onto the rejection's own implied
direction (positive = up for a bullish rejection, negative flipped to
positive = down for a bearish rejection) so both pool onto a common
"did price move the way the rejection implied" scale.

Mechanism, named loser (Part II Sec II.6): a rejection candle is a
plausible signature of a failed aggressive push -- traders who entered
in the direction of the wick (chasing the intrabar extreme) are
underwater and a structurally forced/slow counterparty once the bar
closes against them. Tests whether the market genuinely continues in the
rejection's own direction (their being wrong keeps being exploited) vs.
no effect (the wick was noise, not information) -- does not assume either.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
LOWER_WICK_RATIO = 0.6
BODY_RATIO_MAX = 0.3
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

    rng = df["high"] - df["low"]
    body = (df["close"] - df["open"]).abs()
    upper_wick = df["high"] - df[["close", "open"]].max(axis=1)
    lower_wick = df[["close", "open"]].min(axis=1) - df["low"]

    valid = rng > 0
    lower_wick_ratio = pd.Series(np.nan, index=df.index)
    upper_wick_ratio = pd.Series(np.nan, index=df.index)
    body_ratio = pd.Series(np.nan, index=df.index)
    lower_wick_ratio[valid] = lower_wick[valid] / rng[valid]
    upper_wick_ratio[valid] = upper_wick[valid] / rng[valid]
    body_ratio[valid] = body[valid] / rng[valid]

    bullish_rejection = valid & (lower_wick_ratio >= LOWER_WICK_RATIO) & (body_ratio <= BODY_RATIO_MAX)
    bearish_rejection = valid & (upper_wick_ratio >= LOWER_WICK_RATIO) & (body_ratio <= BODY_RATIO_MAX)

    df["rejection_dir"] = 0
    df.loc[bullish_rejection, "rejection_dir"] = 1
    df.loc[bearish_rejection, "rejection_dir"] = -1

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["rejection_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    rejection_bars = df[df["rejection_dir"] != 0]
    print(f"\n  --- rejection bars (bullish+bearish pooled, n={len(rejection_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = rejection_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS rejection direction" if res.point_estimate > 0 else "CONTRADICTS rejection direction"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_bull = (sig["rejection_dir"] == 1).sum()
    n_bear = (sig["rejection_dir"] == -1).sum()
    print(f"Bullish rejection bars: {n_bull:,}  Bearish rejection bars: {n_bear:,}")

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
