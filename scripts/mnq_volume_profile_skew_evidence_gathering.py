"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.376+)
-- Track B, a genuinely fresh BASE mechanism: the RTH session's own
VOLUME-PROFILE SKEW -- whether a day's own traded volume concentrated
in the UPPER or LOWER half of that day's own high-low range -- predicting
the FOLLOWING day's own direction.

Distinct from every prior volume-profile construction this program has
run: POC (v22.47/322, the single peak bucket's own location relative to
a LEVEL, not a distributional shape measure), Value Area width (v22.75/
199, the RANGE spanned by 70% of volume, not where within the range that
volume sits), and POC migration trend (v22.174/175, the peak bucket's
own multi-day drift, not a same-day shape statistic). This screen asks a
genuinely different question: not WHERE the single busiest price was,
but whether the WHOLE DISTRIBUTION of that day's own volume leaned
toward the top or the bottom of its own range -- a Wyckoff-adjacent
"where was volume concentrated" question distinct from every distance/
crossing/migration construction already tried.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: DISTRIBUTION account -- heavy volume concentrated near the
day's own HIGH, without the session then closing at a fresh high itself
(implying supply was absorbed up there rather than genuinely breaking
out), is a classic Wyckoff "distribution" signature -- informed sellers
using strength to exit into retail buying, predicting REVERSAL the
following day. The mirror (heavy volume near the day's own LOW) is
"accumulation," predicting a bullish reversal. ACCUMULATION-CONTINUES
account -- the opposite reading: heavy volume near an extreme reflects
genuine, still-unfolding conviction at that price level (informed
buyers/sellers actively transacting there), predicting CONTINUATION
the following day, not reversal.

Construction: RTH-only, OHLC+volume. Reuses the coarse volume-profile
binning approach already established for POC/Value-Area screens
(typical price = (H+L+C)/3, binned into BIN_SIZE_POINTS buckets,
weighted by that bar's own volume). volume_skew = (volume in buckets
above the day's own range midpoint - volume in buckets below it) /
total day volume, in [-1, +1]. Extreme-decile skew (both tails) defines
the event; forward return = the FOLLOWING trading day's own full
RTH-session return, signed onto the skew's own implied direction (a
positive/upper skew tests DISTRIBUTION-reversal by signing onto the
NEGATIVE of the skew's own side, and vice versa for ACCUMULATION-
continues, both reported explicitly below).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched.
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

BIN_SIZE_POINTS = 5.0
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_daily_volume_skew(rth: pd.DataFrame) -> pd.DataFrame:
    """For each trading day, the fraction of that day's own RTH volume traded above vs. below
    the day's own high-low range midpoint. Returns a DataFrame indexed by trade_date with
    columns [day_high, day_low, day_open, day_close, volume_skew]."""
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    df = pd.DataFrame({
        "trade_date": rth["trade_date"], "typical_price": typical_price, "volume": rth["volume"],
        "high": rth["high"], "low": rth["low"], "open": rth["open"], "close": rth["close"],
    })
    daily = df.groupby("trade_date").agg(
        day_high=("high", "max"), day_low=("low", "min"),
        day_open=("open", "first"), day_close=("close", "last"),
        total_volume=("volume", "sum"),
    )
    daily["midpoint"] = (daily["day_high"] + daily["day_low"]) / 2.0
    df = df.merge(daily[["midpoint"]], left_on="trade_date", right_index=True)
    df["above"] = (df["typical_price"] > df["midpoint"]).astype(float) * df["volume"]
    df["below"] = (df["typical_price"] <= df["midpoint"]).astype(float) * df["volume"]
    grp = df.groupby("trade_date").agg(vol_above=("above", "sum"), vol_below=("below", "sum"))
    daily = daily.join(grp)
    daily["volume_skew"] = (daily["vol_above"] - daily["vol_below"]) / daily["total_volume"]
    daily["day_ret"] = np.log(daily["day_close"]) - np.log(daily["day_open"])
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    dates_sorted = sorted(daily.index)
    next_ret_map = {dates_sorted[i - 1]: daily.loc[dates_sorted[i], "day_ret"] for i in range(1, len(dates_sorted))}
    daily = daily.copy()
    daily["next_day_ret"] = pd.Series(next_ret_map)
    valid = daily.dropna(subset=["next_day_ret"])

    hi_thresh = valid["volume_skew"].quantile(0.9)
    lo_thresh = valid["volume_skew"].quantile(0.1)
    top_skew = valid[valid["volume_skew"] >= hi_thresh]  # heavy volume near the day's own HIGH
    bottom_skew = valid[valid["volume_skew"] <= lo_thresh]  # heavy volume near the day's own LOW

    print(f"  n TOP-skew days (heavy volume near HIGH): {len(top_skew):,}")
    print(f"  n BOTTOM-skew days (heavy volume near LOW): {len(bottom_skew):,}")

    for name, sub, event_dir in [("TOP-skew (volume near day's HIGH)", top_skew, 1.0),
                                  ("BOTTOM-skew (volume near day's LOW)", bottom_skew, -1.0)]:
        if len(sub) < 20:
            print(f"  {name}: too few events, skipping")
            continue
        print(f"  -- {name} --")
        for account_name, sign_mult in [("DISTRIBUTION/ACCUMULATION-REVERSAL", -1.0),
                                        ("CONTINUATION", 1.0)]:
            signed = (sub["next_day_ret"] * event_dir * sign_mult).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    {account_name}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    print("Computing daily volume-profile skew...")
    daily = compute_daily_volume_skew(rth)
    daily.index = pd.to_datetime(list(daily.index))
    print(f"Total trading days: {len(daily):,}")

    dev = daily[(daily.index >= DEV_START) & (daily.index <= DEV_END)]
    val = daily[(daily.index >= VAL_START) & (daily.index <= VAL_END)]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily volume-profile skew (concentration of volume in the upper vs. lower half of the")
    print("day's own range) -- never before tested in this program as a next-day directional signal.")


if __name__ == "__main__":
    main()
