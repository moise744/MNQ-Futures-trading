"""XAU/USD track (RESEARCH_RULES.md v22.358+) -- the prior-close-vs-VWAP
next-day construction just tested on MNQ (v22.358, MARGINAL for
REVERSION) -- applied fresh to XAU/USD. Built and parameterized
independently per Part I Sec 2/22's own cross-asset-independence
requirement, no assumption the MNQ result transfers. Labeled
OHLC+volume(broker-specific) per Part I Sec 3.

Mechanism, named loser, both tested equally -- identical framing to the
MNQ screen: CONTINUATION account (still-unresolved pressure carries
forward) vs. REVERSION account (a premium/discount relative to
consensus mean-reverts).

Construction: NY-session-only 1-minute bars (build_ny_session,
already-established convention). Causal within-day cumulative VWAP,
using volume.replace(0, NaN) to guard against zero-volume degenerate
bars (the same convention already used for the intraday VWAP-deviation
screen, v22.114); zero-volume days dropped before computing each day's
own final VWAP reading (the same Sunday-stub/thin-quote fix already
established, v20.15/v22.104/v22.114/v22.215). prior_close_vs_vwap =
sign(prior day's own final NY-session close - prior day's own final
VWAP); forward return = today's own full NY-session return.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    typical = (ny["high"] + ny["low"] + ny["close"]) / 3.0
    ny["tp_vol"] = typical * ny["volume"]
    grp = ny.groupby("trade_date")
    vol_sum = grp["volume"].transform("sum")
    cum_tp_vol = grp["tp_vol"].transform("sum")
    ny["day_vwap"] = cum_tp_vol / vol_sum.replace(0, np.nan)

    daily = ny.groupby("trade_date").agg(
        open=("open", "first"), close=("close", "last"), volume=("volume", "sum"), day_vwap=("day_vwap", "last")
    )
    daily.index = pd.to_datetime(daily.index)
    # drop zero-volume/degenerate days before computing sign or shifting -- the same Sunday-stub fix
    daily = daily[daily["volume"] > 0].copy()
    daily["close_vs_vwap"] = np.sign(daily["close"] - daily["day_vwap"])
    daily["session_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    daily["prior_sign"] = daily["close_vs_vwap"].shift(1)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["prior_sign", "session_ret"])
    block = block[block["prior_sign"] != 0]
    print(f"  n days: {len(block):,}")
    if len(block) < 30:
        print("  too few obs, skipping")
        return

    for name, sign in [("CONTINUATION (matches prior day's own close-vs-VWAP sign)", 1), ("REVERSION (against it)", -1)]:
        signed = (block["session_ret"] * block["prior_sign"] * sign).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  -- {name} --  mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Building daily close-vs-VWAP signal (broker-specific volume, Part I Sec 3)...")
    daily = build_daily(ny)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Prior-close-vs-VWAP predicting next-day return, just tested on MNQ (v22.358, MARGINAL for")
    print("REVERSION) -- does the same shape hold on XAU/USD?")


if __name__ == "__main__":
    main()
