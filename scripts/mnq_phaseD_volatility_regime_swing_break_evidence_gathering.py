"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase D, second
screen: volatility-regime conditioning on the swing-structure-break
(reclaim/fade) mechanism. Genuinely distinct base mechanism from Phase
D's own first screen (which conditioned Phase A screen 1's extreme-move
z-score mechanism) -- this conditions Phase B screen 1's own
fractal-swing-point break mechanism (closed MARGINAL after its own
year-by-year replication found the pooled result concentrated in 2020).

Explicitly NOT a rescue attempt -- pre-specified reason (Part I Sec 6,
Sec 19, Sec 25's own "technical setup x volatility-regime interactions"):
if the swing-break reclaim/fade effect (already found to be a small, if
sign-consistent, effect concentrated in the volatile 2020 year within
its own year-by-year replication) is genuinely a volatility-driven
phenomenon, it should be concentrated in high-vol regimes generally
across BOTH dev and validation, not just one calendar year -- a
DIFFERENT and testable prediction than "it happened to be strong in
2020." Both regimes reported in full regardless of outcome (Part I
Sec 12's anti-cherry-picking discipline).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied within each volatility regime
separately. Per this session's own relearned lesson, any promising
regime x dev/validation result will be checked year-by-year before being
reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
Volatility regime computed identically to Phase D screen 1 (trailing
20-trading-day realized RTH daily-return volatility, causal, median-split
within each block).

Construction: reuses the identical frozen K=3 fractal-swing-break
detection from Phase B screen 1 (break_dir, fwd_ret_signed_{h}m already
computed there for h in 5/10/15). Adds the same daily-volatility-regime
conditioning variable as Phase D screen 1, median-split within each
block, and re-runs the significance test on each regime x block cell.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import (
    BLOCK_SIZE,
    FORWARD_HORIZONS,
    SWING_K,
    build_signal as build_swing_signal,
    to_rth,
)

DAILY_VOL_WINDOW_DAYS = 20
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_vol_regime(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["trade_date"] = df.index.date
    daily_close = df.groupby("trade_date")["close"].last()
    daily_open = df.groupby("trade_date")["open"].first()
    daily_ret = np.log(daily_close) - np.log(daily_open)
    daily_realized_vol = daily_ret.rolling(DAILY_VOL_WINDOW_DAYS).std().shift(1)
    daily_realized_vol.index = pd.to_datetime(daily_realized_vol.index).date
    df["daily_realized_vol"] = df["trade_date"].map(daily_realized_vol)
    return df


def run_regime(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = df[df["break_dir"] != 0]
    print(f"  n breaks: {len(break_bars):,}")
    for h in FORWARD_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        lean = "reclaim/fade" if res.point_estimate < 0 else "continuation"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{lean}], "
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, SWING_K={SWING_K}")

    sig = build_swing_signal(rth, swing_k=SWING_K)
    sig = add_vol_regime(sig)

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
    print("sign and clear significance for the SAME regime -- and checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
