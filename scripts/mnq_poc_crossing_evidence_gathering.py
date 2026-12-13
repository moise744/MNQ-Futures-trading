"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.46+) --
a genuinely different construction from every prior level-based screen in
this program: the prior RTH day's own POINT OF CONTROL (POC), the price
level with the most volume traded that day -- a core Market Profile /
Auction Market Theory concept. Every prior level test in this program
(prior-day high/low, overnight high/low, swing points, round numbers)
used a pure PRICE extreme or a fixed grid; POC is fundamentally different
-- a VOLUME-WEIGHTED "consensus fair value" level, which can sit anywhere
within the prior day's own range, not necessarily near either extreme.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: POC represents the price at which the most trading activity
(the broadest participant consensus) occurred -- a MAGNET/REVERSION
account holds this is a genuine fair-value anchor that price is drawn
back toward when it drifts away, with participants who chased price away
from consensus value the structurally over-extended, losing side. A
CONTINUATION account holds that a genuine break away from yesterday's own
consensus value reflects a real shift in the market's own collective
view of fair value, which should continue as new information gets fully
priced in, with participants anchored to the OLD consensus the losing
side.

Construction: each RTH day's own volume profile is approximated by
binning 1-minute typical price (H+L+C)/3 into 5-point buckets, weighted
by that bar's own volume -- a coarse but standard approximation given
only OHLCV bars (no true tick-by-tick volume-at-price). The bucket with
the most cumulative volume is that day's own POC. The FIRST bar on the
FOLLOWING day whose own range crosses the prior day's own POC level
(relative to the day's own opening side of it) defines a crossing event,
mirroring this program's own established prior-day-level breakout
convention (Phase A screen 5, v19.5) -- forward return signed onto
crossing direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed (MNQ-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied from
the first run: dev 2020-2022, validation 2023-2025. Data scope: pure
OHLC+volume, RTH session only (Part I Sec 3).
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
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_daily_poc(rth: pd.DataFrame) -> pd.Series:
    """Coarse volume-profile POC per trading day: bin the bar's own typical price into
    BIN_SIZE_POINTS buckets, weight by that bar's own volume, take the bucket with the most
    cumulative volume. Returns the bucket's own MIDPOINT price, indexed by trade_date."""
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    bucket = (typical_price / BIN_SIZE_POINTS).round() * BIN_SIZE_POINTS
    df = pd.DataFrame({"trade_date": rth["trade_date"], "bucket": bucket, "volume": rth["volume"]})
    vol_by_bucket = df.groupby(["trade_date", "bucket"])["volume"].sum()
    poc = vol_by_bucket.groupby(level=0).idxmax().apply(lambda t: t[1])
    return poc


def build_poc_crossings(rth: pd.DataFrame, poc_by_day: pd.Series) -> pd.DataFrame:
    rth = rth.copy()
    dates_sorted = sorted(poc_by_day.index)
    prior_poc_map = {dates_sorted[i]: poc_by_day[dates_sorted[i - 1]] for i in range(1, len(dates_sorted))}
    rth["prior_poc"] = rth["trade_date"].map(prior_poc_map)

    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    opens = rth["open"].to_numpy()
    poc = rth["prior_poc"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    crossed_today = set()
    direction = np.zeros(len(rth), dtype=int)
    day_open_side = {}  # +1 if the day's own open is BELOW prior_poc (an upward cross is meaningful), -1 if above
    for i in range(len(rth)):
        d = dates[i]
        if d not in day_open_side and not np.isnan(poc[i]):
            day_open_side[d] = 1 if opens[i] < poc[i] else -1
        if np.isnan(poc[i]) or d in crossed_today:
            continue
        side = day_open_side.get(d, 0)
        if side == 1 and highs[i] >= poc[i]:
            direction[i] = 1  # crossed upward through POC
            crossed_today.add(d)
        elif side == -1 and lows[i] <= poc[i]:
            direction[i] = -1  # crossed downward through POC
            crossed_today.add(d)

    rth["poc_cross_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["poc_cross_dir"] != 0].copy()
    print(f"  n POC-crossing events: {len(events):,} "
          f"({(events['poc_cross_dir'] == 1).sum():,} upward, {(events['poc_cross_dir'] == -1).sum():,} downward)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["poc_cross_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION/MAGNET"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing daily Point of Control (coarse volume-profile approximation)...")
    poc_by_day = compute_daily_poc(rth)
    rth = build_poc_crossings(rth, poc_by_day)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A volume-weighted 'consensus fair value' level (Point of Control), genuinely distinct from every")
    print("prior pure-price-extreme level test. Magnet/reversion and continuation pre-registered as equally")
    print("plausible, informative outcomes -- not a directional bet.")


if __name__ == "__main__":
    main()
