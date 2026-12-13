"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.74+) --
a genuinely fresh Market/Auction-Profile construction never tested in
this program: the prior RTH day's own volume-weighted "Value Area" (the
classic 70%-of-volume range around the day's own Point of Control),
distinct from the already-tested single-PRICE POC-crossing screen
(v22.47, NULL) -- this tests a RANGE-based level pair (Value Area High/
Low, VAH/VAL), a materially different auction-theory construct.

Reuses the already-built volume-profile binning approach verbatim from
the POC-crossing screen (v22.47) per Part II Sec II.8's own reuse
discipline; extends it to accumulate volume outward from the POC until
70% of the day's own total volume is captured, giving VAH/VAL.

Mechanism, named loser (Part II Sec II.6): a MAGNET/REVERSION account --
when today's own RTH open sits outside yesterday's own value area, the
first re-entry into that area reflects a genuine pull back toward
yesterday's own consensus fair-value zone, with traders who extrapolate
the "excess" move outside value the losing side (classic auction-market
theory's own "excess reverts" reading). A REJECTION account -- price
re-entering value only to fail and reverse back out reflects a genuine,
still-unresolved search for new value, wrong-footing traders who assume
value always holds. Both tested with equal seriousness.

Construction: RTH-only, pure OHLC+volume (a coarse, bar-level volume-
profile approximation, the same disclosed limitation as v22.47's own
POC construction). Prior day's own VAH/VAL computed from its own volume
profile. A day whose own RTH open sits outside [VAL, VAH] is eligible;
the first bar re-entering the range (crossing back into [VAL, VAH])
defines the event. Forward return signed onto the re-entry's own
direction (positive = continues further INTO/THROUGH the value area,
i.e. reversion toward fair value; negative = rejection, reverses back
out of the range).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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
VALUE_AREA_PCT = 0.70
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_trade_date(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    return rth


def compute_daily_value_area(rth: pd.DataFrame) -> pd.DataFrame:
    """Coarse volume-profile Value Area per trading day: bin typical price into
    BIN_SIZE_POINTS buckets, weight by volume, expand outward from the POC bucket
    accumulating volume until VALUE_AREA_PCT of the day's own total is captured."""
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    bucket = (typical_price / BIN_SIZE_POINTS).round() * BIN_SIZE_POINTS
    df = pd.DataFrame({"trade_date": rth["trade_date"], "bucket": bucket, "volume": rth["volume"]})
    vol_by_bucket = df.groupby(["trade_date", "bucket"])["volume"].sum()

    rows = []
    for day, series in vol_by_bucket.groupby(level=0):
        s = series.droplevel(0).sort_index()
        total = s.sum()
        if total <= 0:
            continue
        poc_bucket = s.idxmax()
        buckets_sorted = sorted(s.index)
        poc_pos = buckets_sorted.index(poc_bucket)
        lo, hi = poc_pos, poc_pos
        captured = s.loc[poc_bucket]
        while captured < VALUE_AREA_PCT * total and (lo > 0 or hi < len(buckets_sorted) - 1):
            vol_below = s.loc[buckets_sorted[lo - 1]] if lo > 0 else -1
            vol_above = s.loc[buckets_sorted[hi + 1]] if hi < len(buckets_sorted) - 1 else -1
            if vol_above >= vol_below:
                hi += 1
                captured += s.loc[buckets_sorted[hi]]
            else:
                lo -= 1
                captured += s.loc[buckets_sorted[lo]]
        rows.append({"trade_date": day, "vah": buckets_sorted[hi] + BIN_SIZE_POINTS / 2,
                     "val": buckets_sorted[lo] - BIN_SIZE_POINTS / 2})
    return pd.DataFrame(rows).set_index("trade_date")


def build_reentry_events(rth: pd.DataFrame, va_by_day: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    dates_sorted = sorted(va_by_day.index)
    prior_vah = {dates_sorted[i]: va_by_day.loc[dates_sorted[i - 1], "vah"] for i in range(1, len(dates_sorted))}
    prior_val = {dates_sorted[i]: va_by_day.loc[dates_sorted[i - 1], "val"] for i in range(1, len(dates_sorted))}
    rth["prior_vah"] = rth["trade_date"].map(prior_vah)
    rth["prior_val"] = rth["trade_date"].map(prior_val)

    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    opens = rth["open"].to_numpy()
    vah = rth["prior_vah"].to_numpy()
    val = rth["prior_val"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    reentered_today = set()
    direction = np.zeros(len(rth), dtype=int)
    day_open_outside = {}  # +1 if open ABOVE vah (re-entry is a downward cross into value), -1 if BELOW val (upward cross)
    for i in range(len(rth)):
        d = dates[i]
        if d not in day_open_outside and not np.isnan(vah[i]):
            if opens[i] > vah[i]:
                day_open_outside[d] = 1
            elif opens[i] < val[i]:
                day_open_outside[d] = -1
            else:
                day_open_outside[d] = 0
        if np.isnan(vah[i]) or d in reentered_today:
            continue
        side = day_open_outside.get(d, 0)
        if side == 1 and lows[i] <= vah[i]:
            direction[i] = -1  # re-entered from above: moving DOWN into value
            reentered_today.add(d)
        elif side == -1 and highs[i] >= val[i]:
            direction[i] = 1  # re-entered from below: moving UP into value
            reentered_today.add(d)

    rth["reentry_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    va = compute_daily_value_area(block)
    marked = build_reentry_events(block, va)
    events = marked[marked["reentry_dir"] != 0].copy()
    print(f"  n value-area re-entry events: {len(events):,}")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["reentry_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "REVERSION (continues into value)" if res.point_estimate > 0 else "REJECTION (reverses back out)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_daily_trade_date(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests reaction to re-entering the prior day's own volume-weighted Value Area (VAH/VAL) after")
    print("opening outside it -- a range-based auction-theory construct, distinct from the POC screen.")


if __name__ == "__main__":
    main()
