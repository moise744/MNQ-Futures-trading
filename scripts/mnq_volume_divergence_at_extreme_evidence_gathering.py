"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.172+)
-- continuing the fourth-independent-directional-edge search with another
structural/microstructure construction: VOLUME DIVERGENCE at a new N-bar
price extreme -- a classical technical-analysis concept (declining volume
at a new high/low as a "waning conviction" warning) never directly tested
in this program. Genuinely distinct from the already-tested Accumulation/
Distribution line divergence (v22.29, NULL for the discrimination
hypothesis) -- that screen compared a CUMULATIVE, close-location-weighted
flow series against price extremes; this compares RAW BAR VOLUME at the
current extreme-setting bar directly against the volume at the PRIOR
extreme-setting bar, the more literal, commonly-taught form of "volume
divergence" (e.g. a new high on lower volume than the prior high).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: WANING-CONVICTION/REVERSAL account -- a new N-bar extreme
set on LOWER volume than the prior extreme-setting bar suggests fewer
participants are actively driving the move, a classic divergence warning
that the move lacks the participation to continue, favoring REVERSAL
with late, low-conviction chasers the losing side. LOW-RESISTANCE/
CONTINUATION account (equally plausible) -- declining volume at a new
extreme could instead reflect a low-resistance environment (few
counterparties left to absorb the move, i.e. an air-pocket-like
continuation, echoing the just-tested LVN screen's own alternative
account) where the move continues easily precisely because so little
opposing volume shows up to arrest it.

Construction: RTH-only, pure OHLC+volume (Part I Sec 3). A rolling
N=20-bar high (or low) is identified causally (no lookahead: only bars
strictly before the current one are compared); the CURRENT bar making a
new N-bar high/low is the event. Its own volume is compared against the
volume of the bar that set the immediately PRIOR (non-overlapping) N-bar
extreme. Divergent = current extreme's own volume < prior extreme's own
volume; Confirmed = current extreme's own volume >= prior. Forward return
signed onto the extreme's own direction, split by Divergent vs Confirmed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

N_BARS = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_extreme_events(rth: pd.DataFrame) -> pd.DataFrame:
    """Identify bars setting a new causal N-bar high or low (rolling max/min of the
    PRIOR N bars, shifted so the current bar's own high/low is compared against
    strictly earlier bars -- no lookahead). Each event is tagged with the volume of
    the immediately preceding (non-overlapping) opposite-or-same-direction extreme
    event of the SAME type (high or low), so "prior extreme" always means the
    previous genuine N-bar-extreme event of that same direction, not merely N bars
    back in calendar time."""
    rth = rth.copy()
    roll_high = rth["high"].rolling(N_BARS, min_periods=N_BARS).max().shift(1)
    roll_low = rth["low"].rolling(N_BARS, min_periods=N_BARS).min().shift(1)
    is_new_high = rth["high"] > roll_high
    is_new_low = rth["low"] < roll_low

    rows = []
    prior_high_vol = None
    prior_low_vol = None
    volumes = rth["volume"].to_numpy()
    idx = rth.index
    nh = is_new_high.to_numpy()
    nl = is_new_low.to_numpy()
    for i in range(len(rth)):
        if nh[i]:
            if prior_high_vol is not None:
                rows.append({"ts": idx[i], "direction": 1, "cur_vol": volumes[i], "prior_vol": prior_high_vol})
            prior_high_vol = volumes[i]
        if nl[i]:
            if prior_low_vol is not None:
                rows.append({"ts": idx[i], "direction": -1, "cur_vol": volumes[i], "prior_vol": prior_low_vol})
            prior_low_vol = volumes[i]
    events = pd.DataFrame(rows).set_index("ts").sort_index()
    events["divergent"] = events["cur_vol"] < events["prior_vol"]
    return events


def run_block(rth_full: pd.DataFrame, events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block_events = events[(events.index.date >= pd.Timestamp(start).date()) & (events.index.date <= pd.Timestamp(end).date())]
    log_close = np.log(rth_full["close"])

    for group_name, mask in [("DIVERGENT (cur vol < prior)", block_events["divergent"]),
                              ("CONFIRMED (cur vol >= prior)", ~block_events["divergent"])]:
        group = block_events[mask]
        print(f"\n  {group_name}: n={len(group):,}")
        if len(group) < 30:
            print("    too few events, skipping")
            continue
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(group.index).dropna()
            e = group.loc[sub_fwd.index]
            signed = (sub_fwd * e["direction"]).tolist()
            res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print(f"Identifying causal {N_BARS}-bar high/low extreme events and their own volume-divergence status...")
    events = build_extreme_events(rth)
    print(f"  Total events: {len(events):,} ({events['divergent'].sum():,} divergent, "
          f"{(~events['divergent']).sum():,} confirmed)")

    run_block(rth, events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Classical volume-divergence-at-extreme concept, tested directly via raw bar volume (distinct")
    print("from the already-tested cumulative A/D-line divergence, v22.29). Waning-conviction/reversal and")
    print("low-resistance/continuation pre-registered as equally plausible outcomes.")


if __name__ == "__main__":
    main()
