"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.342+)
-- Track B, a seventh fresh BASE mechanism this session: the overnight
session's own VWAP POSITION within its own range -- (overnight_vwap -
overnight_low) / (overnight_high - overnight_low), a close-location-value
analogue applied to the ENTIRE overnight session's own volume-weighted
average rather than a single bar's own close. Genuinely distinct from
every prior overnight construction: the overnight-range magnitude
classifier (v22.185, PROMISING/EXPLORATORY) uses the range's own SIZE,
not VWAP's position within it; the overnight-VWAP-deviation screen
(v22.49/50, MARGINAL) measures the RTH OPEN's own displacement FROM
overnight VWAP, not where VWAP itself sits within the overnight range;
the overnight sweep/reclaim and confirmed-breakout screens (v21.6,
v22.340) use the range's own EXTREMES as levels, not this pressure-
positioning measure at all.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a HIGH overnight-VWAP-position (VWAP sits close to the
overnight high) reflects the overnight session's own volume having
concentrated near the top of its own range -- genuine buying pressure
that was absorbed and held elevated, not merely a brief spike -- favoring
CONTINUATION into RTH (a structural change in fair value participants
priced in and defended). Conversely, a LOW position reflects concentrated
selling pressure defended near the range's own low. The REVERSAL account
holds the opposite: an overnight session with volume concentrated near
one extreme reflects an overextended, thin-liquidity imbalance (the
overnight session's own comparatively low participation makes such
concentration more likely a temporary dislocation than genuine value
discovery), favoring mean-reversion once RTH's own deeper liquidity
reasserts.

Construction: reuses compute_overnight_vwap (v22.49) and
compute_overnight_levels (v21.6) verbatim; VWAP position computed once
per trading day, fully known at the RTH open (causal); top/bottom
tercile position (extreme concentration near one end) defines the event;
forward return from the RTH open at the standard horizons, signed onto
CONTINUATION (matching the extreme's own implied direction -- top
tercile -> up, bottom tercile -> down) and REVERSAL (against it).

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
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import compute_overnight_levels
from mnq_overnight_vwap_deviation_evidence_gathering import compute_overnight_vwap

FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n trading days: {len(block):,}")

    lo = block["vwap_pos"].quantile(1 / 3)
    hi = block["vwap_pos"].quantile(2 / 3)
    low_group = block[block["vwap_pos"] <= lo].copy()
    low_group["implied_dir"] = -1
    high_group = block[block["vwap_pos"] >= hi].copy()
    high_group["implied_dir"] = 1
    events = pd.concat([low_group, high_group])
    print(f"  n extreme-position events: {len(events):,} (n low={len(low_group):,}, n high={len(high_group):,})")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_price = np.log(rth_full["close"])
    for name, sign in [("CONTINUATION (matches VWAP-position implied direction)", 1),
                        ("REVERSAL (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            fwd_rets = []
            dirs = []
            for d, row in events.iterrows():
                open_ts = row["open_ts"]
                target_ts = open_ts + pd.Timedelta(minutes=h)
                future_slice = log_price.loc[log_price.index.date == d.date()]
                future_slice = future_slice[future_slice.index >= target_ts]
                if future_slice.empty:
                    continue
                fwd_ret = future_slice.iloc[0] - np.log(row["rth_open"])
                fwd_rets.append(fwd_ret)
                dirs.append(row["implied_dir"])
            if len(fwd_rets) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = np.array(fwd_rets) * np.array(dirs) * sign
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Computing overnight VWAP and overnight high/low per RTH day...")
    overnight_vwap = compute_overnight_vwap(full)
    overnight_hi, overnight_lo = compute_overnight_levels(full)

    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), open_ts=("open", lambda s: s.index[0]))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    daily["overnight_vwap"] = [overnight_vwap.get(d.date()) for d in daily.index]
    daily["overnight_hi"] = [overnight_hi.get(d.date()) for d in daily.index]
    daily["overnight_lo"] = [overnight_lo.get(d.date()) for d in daily.index]
    daily = daily.dropna(subset=["overnight_vwap", "overnight_hi", "overnight_lo"])
    rng = daily["overnight_hi"] - daily["overnight_lo"]
    daily = daily[rng > 0]
    daily["vwap_pos"] = (daily["overnight_vwap"] - daily["overnight_lo"]) / (daily["overnight_hi"] - daily["overnight_lo"])
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Overnight VWAP position within its own range -- a pressure-concentration measure,")
    print("never before tested, genuinely distinct from every other overnight construction.")


if __name__ == "__main__":
    main()
