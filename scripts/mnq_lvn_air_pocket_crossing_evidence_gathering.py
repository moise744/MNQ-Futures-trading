"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.171+)
-- continuing the fourth-independent-directional-edge search, pivoting to
a genuinely structural/microstructure construction per Part I Sec 16's
own MARKET STATE -> EVENT -> REACTION shape, after a run of macro/COT
linear-correlation screens (v22.169-171, all NULL): the LOW VOLUME NODE
(LVN), the "air pocket" concept from Market/Auction Profile theory --
the mirror-image opposite of the already-tested Point of Control (POC,
v22.47, NULL) and Value Area re-entry (v22.75, NULL).

Where POC identifies the price bucket with the MOST traded volume within
a day's own range (a candidate "consensus fair value" magnet), an LVN is
the bucket with the LEAST traded volume WITHIN that same day's own
traded range (excluding untraded buckets outside the day's own high/low,
which are not genuine "air pockets", merely never-visited prices) -- a
price zone the market passed through quickly with comparatively little
participation, auction-theory's own classic account of a thin,
low-conviction area.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: AIR-POCKET/PASS-THROUGH account -- an LVN reflects a price
zone with objectively demonstrated LOW participant interest (few
willing buyers/sellers transacted there); when price revisits it, it
should pass through it QUICKLY (favoring CONTINUATION through the level,
since there is little resting liquidity/conviction to arrest the move) --
participants attempting to fade or defend a thin zone are the
structurally disadvantaged side. MAGNET/FILL account (equally plausible,
tested with no less seriousness): an unusually thin zone could instead
represent an unresolved, still-attractive price the market skipped past
too quickly the first time, drawing price back to "fill in" and properly
auction that level, favoring REVERSION once reached.

Construction: reuses the identical coarse volume-profile-binning
approach from the already-tested POC screen (v22.47) verbatim -- same
BIN_SIZE_POINTS, same typical-price/volume aggregation -- but selects
the MINIMUM-volume bucket strictly WITHIN the day's own [low, high]
range (never a bucket outside the day's own traded range, which would
be a data artifact, not a genuine low-participation zone) instead of
the maximum. The FIRST bar on the FOLLOWING day whose own range crosses
the prior day's own LVN level (relative to the day's own opening side of
it) defines a crossing event, mirroring the already-established POC/
prior-day-level breakout convention.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025. Data scope: pure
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


def compute_daily_lvn(rth: pd.DataFrame) -> pd.Series:
    """Coarse volume-profile LVN per trading day: bin the bar's own typical price into
    BIN_SIZE_POINTS buckets, weight by that bar's own volume, take the bucket -- among
    those strictly within that day's own [low, high] traded range -- with the LEAST
    cumulative volume. Returns the bucket's own midpoint price, indexed by trade_date.
    A day needs at least 3 distinct traded buckets for "least of several" to be a
    meaningful concept (excludes degenerate near-flat days)."""
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    bucket = (typical_price / BIN_SIZE_POINTS).round() * BIN_SIZE_POINTS
    df = pd.DataFrame({"trade_date": rth["trade_date"], "bucket": bucket, "volume": rth["volume"]})
    vol_by_bucket = df.groupby(["trade_date", "bucket"])["volume"].sum()

    lvn = {}
    for date, sub in vol_by_bucket.groupby(level=0):
        buckets = sub.droplevel(0)
        if len(buckets) < 3:
            continue
        lvn[date] = buckets.idxmin()
    return pd.Series(lvn)


def build_lvn_crossings(rth: pd.DataFrame, lvn_by_day: pd.Series) -> pd.DataFrame:
    rth = rth.copy()
    dates_sorted = sorted(lvn_by_day.index)
    prior_lvn_map = {dates_sorted[i]: lvn_by_day[dates_sorted[i - 1]] for i in range(1, len(dates_sorted))}
    rth["prior_lvn"] = rth["trade_date"].map(prior_lvn_map)

    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    opens = rth["open"].to_numpy()
    lvn = rth["prior_lvn"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    crossed_today = set()
    direction = np.zeros(len(rth), dtype=int)
    day_open_side = {}
    for i in range(len(rth)):
        d = dates[i]
        if d not in day_open_side and not np.isnan(lvn[i]):
            day_open_side[d] = 1 if opens[i] < lvn[i] else -1
        if np.isnan(lvn[i]) or d in crossed_today:
            continue
        side = day_open_side.get(d, 0)
        if side == 1 and highs[i] >= lvn[i]:
            direction[i] = 1
            crossed_today.add(d)
        elif side == -1 and lows[i] <= lvn[i]:
            direction[i] = -1
            crossed_today.add(d)

    rth["lvn_cross_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["lvn_cross_dir"] != 0].copy()
    print(f"  n LVN-crossing events: {len(events):,} "
          f"({(events['lvn_cross_dir'] == 1).sum():,} upward, {(events['lvn_cross_dir'] == -1).sum():,} downward)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["lvn_cross_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "AIR-POCKET/PASS-THROUGH (continuation)" if res.point_estimate > 0 else "MAGNET/FILL (reversion)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing daily Low Volume Node (coarse volume-profile approximation)...")
    lvn_by_day = compute_daily_lvn(rth)
    rth = build_lvn_crossings(rth, lvn_by_day)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A volume-weighted 'air pocket' level (Low Volume Node), the mirror-image opposite of the")
    print("already-tested POC. Pass-through and magnet/fill pre-registered as equally plausible outcomes.")


if __name__ == "__main__":
    main()
