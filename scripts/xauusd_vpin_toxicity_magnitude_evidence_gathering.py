"""XAU/USD track (RESEARCH_RULES.md v22.197+) -- cross-instrument replication of
the VPIN (Volume-Synchronized Probability of Informed Trading) magnitude
classifier already validated on MNQ (v22.160, PROMISING/EXPLORATORY).
Never attempted on XAU/USD before this screen. Built and parameterized
independently, no assumption the MNQ result transfers (Part I Sec 2/22).

Data-scope disclosure (Part I Sec 3): XAU/USD's own volume is
Dukascopy's own broker-specific tick-derived measure, not a
consolidated market-wide tape -- this finding, if any, is labeled
OHLC+volume(broker-specific) throughout.

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
identical to the MNQ screen -- elevated VPIN (order-flow toxicity, via
Bulk Volume Classification on a volume clock) precedes liquidity
withdrawal/elevated volatility as market makers protect themselves once
informed flow is inferred from the imbalance itself.

Construction: identical Bulk Volume Classification methodology as
v22.160, applied to the FULL (24-hour, not session-restricted) XAU/USD
corpus, since this instrument has no single "regular session" the way
MNQ has RTH -- volume-clock buckets sized from a trailing 20-CALENDAR
-day average daily volume, ~50 buckets/day.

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

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range
from mnq_vpin_toxicity_magnitude_evidence_gathering import build_vpin

BUCKETS_PER_DAY = 50
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30


def build_volume_buckets(full: pd.DataFrame) -> pd.DataFrame:
    full = full.set_index("timestamp").copy()
    full = full[full["volume"] > 0]  # exclude stale/flat-quote bars (v20.15's own established fix)
    full["utc_date"] = full.index.date
    daily_vol = full.groupby("utc_date")["volume"].sum()
    daily_vol.index = pd.to_datetime(daily_vol.index)
    trailing_avg_vol = daily_vol.rolling(20, min_periods=20).mean().shift(1)
    bucket_size_by_date = trailing_avg_vol / BUCKETS_PER_DAY

    full["bucket_size"] = full["utc_date"].map(lambda d: bucket_size_by_date.get(pd.Timestamp(d), np.nan))
    full = full.dropna(subset=["bucket_size"])
    full = full[full["bucket_size"] > 0]

    bucket_ts, bucket_close, bucket_vol = [], [], []
    cum_vol = 0.0
    for ts, row in full.iterrows():
        cum_vol += row["volume"]
        if cum_vol >= row["bucket_size"]:
            bucket_ts.append(ts)
            bucket_close.append(row["close"])
            bucket_vol.append(cum_vol)
            cum_vol = 0.0

    buckets = pd.DataFrame({"timestamp": bucket_ts, "close": bucket_close, "volume": bucket_vol})
    return buckets.set_index("timestamp")


def run_block(full_indexed: pd.DataFrame, buckets_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    b_block = buckets_full[(buckets_full.index >= pd.Timestamp(start, tz="UTC")) &
                            (buckets_full.index <= pd.Timestamp(end, tz="UTC"))]
    valid = b_block.dropna(subset=["vpin"])
    threshold = valid["vpin"].quantile(0.90)
    events = valid[valid["vpin"] >= threshold]
    print(f"  n volume-buckets total: {len(b_block):,}, n elevated-VPIN events: {len(events):,}")

    r_block = full_indexed[(full_indexed.index >= pd.Timestamp(start, tz="UTC")) &
                            (full_indexed.index <= pd.Timestamp(end, tz="UTC"))]
    log_close = np.log(r_block["close"])
    ret_1m = log_close.diff()

    for h in FORWARD_HORIZONS_MIN:
        fwd_vol = ret_1m.rolling(h).std().shift(-h)
        matched = fwd_vol.reindex(events.index, method="nearest", tolerance=pd.Timedelta(minutes=2)).dropna()
        vpin_vals = events["vpin"].reindex(matched.index)
        res = block_bootstrap_correlation(vpin_vals.tolist(), matched.tolist(), block_size=BLOCK_SIZE,
                                           n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(matched):,}, r={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    full_indexed = full.set_index("timestamp")

    print("Building volume-clock buckets (Bulk Volume Classification, ~50/day)...")
    buckets = build_volume_buckets(full)
    buckets = build_vpin(buckets)
    print(f"Total buckets (2020-2025): {len(buckets):,}")

    run_block(full_indexed, buckets, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(full_indexed, buckets, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 90)
    print("Cross-instrument test of MNQ's own v22.160 VPIN finding, built fresh, not assumed to transfer.")
    print("OHLC+volume(broker-specific) per Part I Sec 3.")


if __name__ == "__main__":
    main()
