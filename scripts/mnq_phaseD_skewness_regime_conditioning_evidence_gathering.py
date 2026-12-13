"""OHLC-Based Technical Edge Discovery Program -- direct test of the
refined hypothesis from the yearly volatility diagnostic
(MNQ_OHLC_YEARLY_VOLATILITY_REGIME_DIAGNOSTIC.md): that 2020's own
specific CHARACTER (a sharp, negatively-skewed crash followed by a fast
recovery) rather than volatility LEVEL alone is the more precise
candidate mechanism behind this session's own six incidental
2020-concentration findings. 2022, which exceeded 2020 on every simple
volatility measure, did not show the same incidental pattern -- this
screen tests whether a SKEWNESS-based regime split (rather than the
magnitude-based split already used in Phase D) better isolates whatever
effect exists.

Pre-specified reason (Part I Sec 6, Sec 19, Sec 25's own "technical
setup x volatility-regime interactions", extended here to a skewness
regime): if the diagnostic's own refined account is correct, Phase A
screen 1's own extreme-move-reversal mechanism should concentrate more
cleanly in NEGATIVE-skew (crash-like) regimes than in high-magnitude
regimes generally (Phase D screen 1 already tested magnitude and found
a real but not-fully-validation-surviving effect there).

Genuinely distinct conditioning variable from every prior screen: uses
trailing REALIZED SKEWNESS of daily returns (a shape/asymmetry measure),
not realized volatility (a magnitude measure) -- Phase D's own prior two
screens both used volatility magnitude.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied within each skew regime separately.
Both regimes reported in full regardless of outcome (Part I Sec 12's own
anti-cherry-picking discipline) -- this is not a rescue attempt of
Phase A screen 1 (already closed MARGINAL), it is a direct, disclosed
test of a specific, newly-refined hypothesis.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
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

SKEW_WINDOW_DAYS = 20
BLOCK_SIZE = 30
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

    # Trailing 20-day realized SKEWNESS of the daily RTH open-to-close return, shifted by 1 full
    # day (causal -- known before the current day's own session opens), broadcast onto every
    # intraday bar of that day. A crash-and-recovery period shows markedly negative skew.
    df["trade_date"] = df.index.date
    daily_close = df.groupby("trade_date")["close"].last()
    daily_open = df.groupby("trade_date")["open"].first()
    daily_ret = np.log(daily_close) - np.log(daily_open)
    daily_skew = daily_ret.rolling(SKEW_WINDOW_DAYS).skew().shift(1)
    daily_skew.index = pd.to_datetime(daily_skew.index).date
    df["daily_realized_skew"] = df["trade_date"].map(daily_skew)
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
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    for block_label, start, end in [("DEVELOPMENT", DEV_START, DEV_END), ("VALIDATION", VAL_START, VAL_END)]:
        block = sig[(sig.index.date >= pd.Timestamp(start).date()) & (sig.index.date <= pd.Timestamp(end).date())]
        block = block.dropna(subset=["daily_realized_skew"])
        skew_median = block["daily_realized_skew"].median()
        neg_skew = block[block["daily_realized_skew"] <= skew_median]
        pos_skew = block[block["daily_realized_skew"] > skew_median]
        run_regime(neg_skew, f"{block_label} block ({start}..{end}) -- NEGATIVE-skew regime (crash-like, below own median)")
        run_regime(pos_skew, f"{block_label} block ({start}..{end}) -- POSITIVE-skew regime (above own median)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10), applied within EACH skew regime separately: only")
    print("encouraging if BOTH development and validation show the same sign and significance for the")
    print("SAME regime -- checked year-by-year before being trusted if it passes both gates.")


if __name__ == "__main__":
    main()
