"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase A (Part I
Sec 25): the program's own first Discovery-phase screen. Pure OHLC price
behavior -- does an unusually large, fast short-term move predict
reversal or continuation over the following minutes?

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. The split-sample
discipline (Part I Sec 10) is applied from this very first screen, not as
an afterthought: both a development and a validation block are computed
and reported together, and no result here is described as encouraging
unless it clears both.

Data scope (Part I Sec 3): pure OHLC only, RTH session only (09:30-16:00
America/New_York), matching the program's own hard requirement that final
MNQ deployment is intraday-only -- volume is not used at all in this first
pass (Restriction 3's own "pure OHLC first" priority).

Construction: for each RTH minute bar, compute a 5-minute trailing return,
z-scored against its own trailing 20-trading-day realized-volatility
estimate of 5-minute returns (a causal, expanding/rolling window using
only information available up to and including the current bar -- no
lookahead). An "extreme move" is the top/bottom decile of this z-score's
own historical distribution at each point in time. The forward target is
the next 5/10/15-minute return from the bar immediately following the
extreme move's own last bar.

Mechanism, named loser (Part II Sec II.6): an unusually fast, large move
is plausibly driven by aggressive order flow temporarily pushing price
through resting liquidity, beyond a level the broader market agrees on --
late entrants chasing the move at its own exhaustion point are the
structurally slow/forced counterparty if a reversal mechanism holds; a
genuine information-driven move with under-reacting participants is the
counter-mechanism if continuation holds instead. This screen does not
assume either -- Part I Sec 11 of this document explicitly requires
testing both.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
ZSCORE_WINDOW_MINUTES = 20 * 390  # ~20 trading days of RTH minutes, causal trailing window
EXTREME_PERCENTILE = 0.90  # top/bottom decile of the trailing z-score distribution
RETURN_WINDOW = 5  # minutes, the "extreme move" measurement window
FORWARD_HORIZONS = [5, 10, 15]  # minutes, forward from the extreme move's own last bar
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
    df["ret_5m"] = df["log_close"].diff(RETURN_WINDOW)
    # Causal trailing realized-vol estimate of the 5m-return series (expanding-safe rolling std,
    # shifted by 1 so the current bar's own realized return never contributes to its own z-score).
    df["ret_5m_vol"] = df["ret_5m"].rolling(ZSCORE_WINDOW_MINUTES, min_periods=390).std().shift(1)
    df["ret_5m_z"] = df["ret_5m"] / df["ret_5m_vol"]
    for h in FORWARD_HORIZONS:
        df[f"fwd_ret_{h}m"] = df["log_close"].shift(-h) - df["log_close"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    valid = df.dropna(subset=["ret_5m_z"])
    hi = valid["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = valid[(valid["ret_5m_z"] >= hi) | (valid["ret_5m_z"] <= lo)]
    print(f"  n bars total: {len(valid):,}, extreme-move bars (top/bottom {int((1 - EXTREME_PERCENTILE) * 100)}%): "
          f"{len(extreme):,} ({len(extreme) / len(valid) * 100:.1f}%)")
    print(f"  z-score thresholds: hi={hi:.3f}, lo={lo:.3f}")

    for h in FORWARD_HORIZONS:
        sub = extreme.dropna(subset=[f"fwd_ret_{h}m"])
        if len(sub) < 30:
            print(f"  horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        xs = sub["ret_5m_z"].to_numpy()
        ys = sub[f"fwd_ret_{h}m"].to_numpy()
        res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "REVERSAL-leaning" if res.point_estimate < 0 else "CONTINUATION-leaning"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} "
              f"[{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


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
    print("Split-sample discipline applied from this first screen (Part I Sec 10): a result is only")
    print("described as encouraging if BOTH development and validation show the same sign and clear")
    print("significance at the same horizon -- a pooled-only or validation-only pass is not sufficient.")


if __name__ == "__main__":
    main()
