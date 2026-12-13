"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.389+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

The DIRECTION analog of the already-validated 30-minute REALIZED-RANGE
persistence classifier (v22.166/167, PROMISING/EXPLORATORY for
magnitude, Question A only): at the identical non-overlapping 30-minute
intraday granularity, does a block's own net DIRECTION (not its
magnitude) predict the immediately following same-day block's own
direction? Never tested at this specific granularity before -- distinct
from the daily-resolution lag-1 return autocorrelation screen (v22.364,
MARGINAL) and every 1-minute-bar streak construction.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (intraday momentum persisting over a half-hour
scale) vs. REVERSAL (a half-hour move exhausts and mean-reverts) --
direction not assumed in advance.

Construction: reuses the identical `build_signal()` non-overlapping
30-minute same-day block infrastructure from v22.166 verbatim (day
-boundary-respecting, no lookahead across the overnight gap); adds
block-level open/close to compute block_direction = sign(close - open);
target = sign of the immediately following same-day block's own
direction. Primary output: P(next block's own direction matches current
block's own direction) tested against a null of 0.5 via block-bootstrap
on the binary match indicator ("bets," one observation per block-pair,
Part I Sec 14).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- a genuinely NEW
base mechanism.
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

WINDOW_MIN = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    blocks = []
    for date, day_df in rth.groupby("trade_date"):
        b = day_df.resample(f"{WINDOW_MIN}min", label="right", closed="left").agg(
            open=("open", "first"), close=("close", "last")
        ).dropna()
        b["trade_date"] = date
        blocks.append(b)
    bars = pd.concat(blocks).sort_index()
    bars["block_ret"] = np.log(bars["close"] / bars["open"])
    bars = bars[bars["block_ret"] != 0]
    bars["direction"] = np.sign(bars["block_ret"])

    bars["fwd_direction_raw"] = bars["direction"].shift(-1)
    bars["fwd_trade_date"] = bars["trade_date"].shift(-1)
    bars["fwd_direction"] = bars["fwd_direction_raw"].where(bars["fwd_trade_date"] == bars["trade_date"])
    bars["fwd_ret_raw"] = bars["block_ret"].shift(-1)
    bars["fwd_ret"] = bars["fwd_ret_raw"].where(bars["fwd_trade_date"] == bars["trade_date"])
    return bars.dropna(subset=["direction", "fwd_direction", "fwd_ret"])


def run_block(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (bars.index <= pd.Timestamp(end, tz="America/New_York"))]
    match = (block["fwd_direction"] == block["direction"]).astype(int)
    print(f"  n block-pairs: {len(block):,}")

    res = block_bootstrap_mean(match.tolist(), block_size=13, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["fwd_ret"] * block["direction"]).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=13, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(next block continues current block's direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed next-block return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(bars: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(30-min block direction continuation)\n{'=' * 90}")
    for year in years:
        sub = bars[(bars.index >= pd.Timestamp(f"{year}-01-01", tz="America/New_York")) &
                   (bars.index <= pd.Timestamp(f"{year}-12-31", tz="America/New_York"))]
        if len(sub) < 100:
            print(f"  {year}: too few obs, skipping")
            continue
        match = (sub["fwd_direction"] == sub["direction"]).astype(int)
        res = block_bootstrap_mean(match.tolist(), block_size=13, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal(rth)
    print(f"Total usable block-pairs: {len(bars):,}")

    run_block(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_year_check(bars, [2020, 2021, 2022, 2023, 2024, 2025])

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Primary output: conditional directional probability (P(continuation) vs. 50%), effect size,")
    print("year-by-year stability, and dev/validation OOS result -- per the v22.385 refined objective.")


if __name__ == "__main__":
    main()
