"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.213+)
-- continuing the fourth-independent-directional-edge search: does the
RTH open's own position relative to YESTERDAY's own session VWAP (a
continuously volume-weighted "fair value" anchor) predict today's own
full-session direction? Genuinely distinct reference level from
everything already tested: prior-day close (the gap screens), prior-day
high/low (breakout/sweep families), and POC (a discrete, single-bucket
volume-profile maximum, v22.47/174) -- VWAP is a continuously-weighted
average across the ENTIRE day's own volume distribution, a materially
different "center of gravity" than any of those.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: ABOVE-VWAP-OPEN account -- opening above yesterday's own
volume-weighted fair value suggests genuine incremental buying interest
building since yesterday's own average transaction price, favoring
CONTINUATION (further strength) with participants still anchored to the
old, lower fair value the losing side. BELOW-VWAP-OPEN account is the
mirror; a REVERSION account is equally plausible -- an open far from
yesterday's own VWAP could instead reflect an overnight overreaction
that partially reverts back toward that anchor once RTH trading
resumes.

Construction: RTH-only, pure OHLC+volume. Yesterday's own session VWAP
= volume-weighted average of typical price ((H+L+C)/3) over that day's
own RTH bars. Today's own gap-from-VWAP = today's RTH open minus
yesterday's own VWAP, causally normalized by a trailing 20-day average
of |gap-from-VWAP| (to control for MNQ's own multi-year price-level
drift). Forward return = today's own full-session return (close vs.
open), signed onto the gap's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

ADR_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["typical_price"] = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    rth["pv"] = rth["typical_price"] * rth["volume"]

    daily = rth.groupby("trade_date").agg(
        rth_open=("open", "first"), rth_close=("close", "last"),
        pv_sum=("pv", "sum"), vol_sum=("volume", "sum"),
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["vwap"] = daily["pv_sum"] / daily["vol_sum"]
    daily["prior_vwap"] = daily["vwap"].shift(1)
    daily["gap_from_vwap"] = daily["rth_open"] - daily["prior_vwap"]
    daily["gap_dir"] = np.sign(daily["gap_from_vwap"])
    daily["full_ret"] = np.log(daily["rth_close"] / daily["rth_open"])

    trailing_avg_abs_gap = daily["gap_from_vwap"].abs().shift(1).rolling(ADR_WINDOW).mean()
    daily["gap_ratio"] = daily["gap_from_vwap"].abs() / trailing_avg_abs_gap
    return daily.dropna(subset=["full_ret", "gap_dir", "gap_ratio"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    block = block[block["gap_dir"] != 0]
    print(f"  n trading days: {len(block):,}")
    signed = (block["full_ret"] * block["gap_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (extends away from prior VWAP)" if res.point_estimate > 0 else "REVERSION (back toward prior VWAP)"
    print(f"  full-session return signed onto open-vs-prior-VWAP direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building open-vs-prior-day-VWAP panel...")
    panel = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Prior-day session VWAP as a reference level -- genuinely distinct from prior close, prior")
    print("high/low, and POC. Continuation and reversion pre-registered as equally plausible outcomes.")


if __name__ == "__main__":
    main()
