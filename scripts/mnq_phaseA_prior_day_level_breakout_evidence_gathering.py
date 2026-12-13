"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase A, fifth
screen: prior-day high/low breakout. Genuinely distinct from all four
prior screens (magnitude z-score, streak-length persistence, single-bar
wick/body geometry, rolling-range compression) -- this one conditions on
an objectively measurable, well-known SESSION-LEVEL price level (the
prior RTH day's own high and low), not a rolling intraday statistic.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each RTH trading day, compute the PRIOR RTH day's own
high and low (known in full before the current day's own open -- no
lookahead). Within the current day, identify the first bar whose own
close breaks above the prior day's high (up-break) or below the prior
day's low (down-break); only the first such break per day per direction
is used (a day can register both an up-break and a down-break if it
happens to break both levels, but never the same level twice). Forward
5/10/15-minute return from the break bar, signed onto the break's own
direction.

Mechanism, named loser (Part II Sec II.6): the prior day's high/low is a
widely-observed, well-known reference level -- plausibly a magnet for
resting stop orders on both sides. BREAKOUT-CONTINUATION mechanism:
stops triggered by the break add fuel to the move, with traders faded
against the level (expecting it to hold) the losing counterparty.
FALSE-BREAKOUT/FADE mechanism: the level is well-known enough that
liquidity is deliberately provided just beyond it, with breakout-chasers
entering late at the extreme the losing counterparty once the move fails.
Both tested, neither assumed (Part I Sec 11).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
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
    df["trade_date"] = df.index.date

    daily = df.groupby("trade_date").agg(day_high=("high", "max"), day_low=("low", "min"))
    daily["prior_day_high"] = daily["day_high"].shift(1)
    daily["prior_day_low"] = daily["day_low"].shift(1)

    df = df.join(daily[["prior_day_high", "prior_day_low"]], on="trade_date")

    up_break_bar = df["close"] > df["prior_day_high"]
    down_break_bar = df["close"] < df["prior_day_low"]

    # First break per day per direction only (no lookahead -- a purely backward-looking "have we
    # already broken this level today" check via cumulative any() up to and including this bar).
    first_up = up_break_bar & ~up_break_bar.groupby(df["trade_date"]).cumsum().shift(1).fillna(0).astype(bool)
    first_down = down_break_bar & ~down_break_bar.groupby(df["trade_date"]).cumsum().shift(1).fillna(0).astype(bool)

    df["break_dir"] = 0
    df.loc[first_up & df["prior_day_high"].notna(), "break_dir"] = 1
    df.loc[first_down & df["prior_day_low"].notna(), "break_dir"] = -1

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["break_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = df[df["break_dir"] != 0]
    print(f"\n  --- prior-day-level breaks (up+down pooled, n={len(break_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS break direction (continuation)" if res.point_estimate > 0 else "CONTRADICTS break direction (fade)"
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
    print(f"Up-breaks (first per day): {n_up:,}  Down-breaks (first per day): {n_down:,}")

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
