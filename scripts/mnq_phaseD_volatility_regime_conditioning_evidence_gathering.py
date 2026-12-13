"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase D, first
screen: volatility-regime conditioning on the extreme-move-reversal
mechanism. The program's first Phase D candidate, following Phase A-C
(11 screens total, all closed at NULL or MARGINAL).

This is explicitly NOT a rescue attempt of Phase A's own first screen
(extreme-move reversal, closed MARGINAL: dev significant all 3 horizons,
validation same-signed but faded). Per Part I Sec 25's own research
order, Phase D's stated purpose is "technical setup x volatility-regime
interactions" -- testing whether an already-examined mechanism's own
strength varies by volatility regime is exactly what this phase exists
to do, not a post-hoc narrowing chasing significance (Part I Sec 12's
own anti-rescue rule concerns adding conditions AFTER seeing a result to
selectively keep the favorable subset; here, BOTH regimes are reported in
full, unconditionally, exactly as pre-specified below, with no cherry-
picking of whichever regime looks better). Pre-specified reason (Part I
Sec 6, Sec 19): a high-realized-volatility regime plausibly reflects more
urgent/forced order flow, consistent with the SAME exhaustion-based
reversal mechanism Phase A screen 1 already names as its own candidate
explanation -- so if that mechanism is real, it should plausibly be
concentrated in high-vol regimes, not spread evenly across all regimes.
This is a test of Question A/B distinction (Part I Sec 6): volatility
regime is used ONLY as a conditioning variable on an independently-named
mechanism, never restated as a standalone directional predictor itself.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied WITHIN each volatility regime
separately. Per this session's own relearned lesson, any promising
regime x dev/validation result will be checked year-by-year before being
reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
Volatility regime is computed from OHLC-derived realized volatility only
(a trailing 20-day realized RTH-return volatility, causal/shifted) --
not VIX/VXN, keeping this screen strictly OHLC-only per Part I Sec 3's
own priority ordering, even though Part I Sec 19 would separately permit
VIX/VXN as an external conditioning variable.

Construction: reuses the IDENTICAL frozen construction from Phase A
screen 1 (5-minute return z-scored against its own causal trailing
20-day realized-vol estimate, top/bottom decile = "extreme move",
forward 5/10/15-minute return as target). Adds one new conditioning
variable: a trailing 20-TRADING-DAY realized volatility of the RTH
session's own daily (open-to-close) returns, shifted by one full day
(causal -- known before the current day's own session begins), then
median-split within EACH block (dev, validation) separately into
HIGH-vol and LOW-vol regimes. The underlying extreme-move signal and
horizons are unchanged from Phase A screen 1 -- only the regime split is
new.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseA_extreme_move_reversal_evidence_gathering import (
    EXTREME_PERCENTILE,
    FORWARD_HORIZONS,
    RETURN_WINDOW,
    ZSCORE_WINDOW_MINUTES,
    to_rth,
)

BLOCK_SIZE = 30
DAILY_VOL_WINDOW_DAYS = 20

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    df["ret_5m"] = df["log_close"].diff(RETURN_WINDOW)
    df["ret_5m_vol"] = df["ret_5m"].rolling(ZSCORE_WINDOW_MINUTES).std().shift(1)
    df["ret_5m_z"] = df["ret_5m"] / df["ret_5m_vol"]

    for h in FORWARD_HORIZONS:
        df[f"fwd_ret_{h}m"] = df["log_close"].shift(-h) - df["log_close"]

    # Daily realized-volatility regime: trailing 20-trading-day std of the RTH open-to-close daily
    # return, computed at the DAY level then shifted by 1 full day (causal -- known before the
    # current day's own session opens) and broadcast back onto every intraday bar of that day.
    df["trade_date"] = df.index.date
    daily_close = df.groupby("trade_date")["close"].last()
    daily_open = df.groupby("trade_date")["open"].first()
    daily_ret = (np.log(daily_close) - np.log(daily_open))
    daily_realized_vol = daily_ret.rolling(DAILY_VOL_WINDOW_DAYS).std().shift(1)
    daily_realized_vol.index = pd.to_datetime(daily_realized_vol.index).date
    df["daily_realized_vol"] = df["trade_date"].map(daily_realized_vol)
    return df


def run_regime(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    thresh_hi = df["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    thresh_lo = df["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = df[(df["ret_5m_z"] >= thresh_hi) | (df["ret_5m_z"] <= thresh_lo)].dropna(subset=["ret_5m_z"])
    print(f"  n extreme-move bars: {len(extreme):,}")
    for h in FORWARD_HORIZONS:
        sub = extreme.dropna(subset=[f"fwd_ret_{h}m"])
        xs = sub["ret_5m_z"].to_numpy()
        ys = sub[f"fwd_ret_{h}m"].to_numpy()
        res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "REVERSAL-leaning" if res.point_estimate < 0 else "CONTINUATION-leaning"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    for block_label, start, end in [("DEVELOPMENT", DEV_START, DEV_END), ("VALIDATION", VAL_START, VAL_END)]:
        block = sig[(sig.index.date >= pd.Timestamp(start).date()) & (sig.index.date <= pd.Timestamp(end).date())]
        block = block.dropna(subset=["daily_realized_vol"])
        vol_median = block["daily_realized_vol"].median()
        hi_vol = block[block["daily_realized_vol"] > vol_median]
        lo_vol = block[block["daily_realized_vol"] <= vol_median]
        run_regime(hi_vol, f"{block_label} block ({start}..{end}) -- HIGH-vol regime (above own median)")
        run_regime(lo_vol, f"{block_label} block ({start}..{end}) -- LOW-vol regime (at/below own median)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10), applied within EACH volatility regime separately:")
    print("a result is only described as encouraging if BOTH development and validation show the same")
    print("sign and clear significance for the SAME regime -- and, per this session's own relearned")
    print("lesson, checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
