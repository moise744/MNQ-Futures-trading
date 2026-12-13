"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.329+)
-- the closest possible analog to the filter recipe that already sharpened
`MNQ_CAA1` (v22.206-207: LOW overnight-range entry filter). Applies the
SAME conditioning variable to the overnight-level sweep-failure-reclaim
candidate (v21.6, MARGINAL -- the best MAE/MFE ratio, 1.133 pooled, found
among any ACTIVE-list mechanism this program has produced), which uses
the overnight session's own high/low as its own reference level -- the
most structurally direct match yet: `MNQ_CAA1`'s reference level is the
prior RTH day's own range; this candidate's reference level IS the
overnight session itself, so overnight range is not merely a related
regime variable, it is the reference window's OWN size.

Distinct from every prior conditioning attempt on v21.6 (clustering-
ratio, v22.2/5, REJECTED for a frozen-threshold filter; directional
asymmetry up- vs. down-sweep, v22.286, NULL) -- overnight RANGE (the
level's own formation-window size) has never been tried.

Mechanism, both tested with equal seriousness: NARROW-overnight-range
account -- a level formed during a genuinely quiet overnight session is
a cleaner, more meaningful support/resistance boundary (less noise in
its own formation), favoring a stronger, more reliable fade/reclaim.
WIDE-overnight-range account -- a level formed during an already-volatile
overnight session reflects a boundary that has already been tested
under real pressure, favoring a stronger reaction when it is swept again
during RTH (more "significant" precisely because it survived a volatile
night).

Construction: reuses the frozen overnight-level sweep/reclaim event
population verbatim (v21.6); each event tagged with that day's own
overnight range (v22.185's own already-validated magnitude classifier,
recomputed here via the identical binary-search windowing pattern),
terciled within each block separately.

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
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import (
    compute_overnight_levels, to_rth, find_sweeps_and_reclaims,
)

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    events = block[block["reclaim_dir"] != 0].copy()
    print(f"  n reclaim events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    rng_lo = events["overnight_range_size"].quantile(1 / 3)
    rng_hi = events["overnight_range_size"].quantile(2 / 3)

    log_close = np.log(rth_full["close"])
    for name, mask in [("NARROW overnight range", events["overnight_range_size"] <= rng_lo),
                        ("MID overnight range", (events["overnight_range_size"] > rng_lo) & (events["overnight_range_size"] < rng_hi)),
                        ("WIDE overnight range", events["overnight_range_size"] >= rng_hi)]:
        sub = events.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            if len(sub_fwd) < 15:
                print(f"    horizon={h}m: too few obs (n={len(sub_fwd)}), skipping")
                continue
            signed = sub_fwd * (-e["reclaim_dir"])
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Computing overnight-session high/low per RTH day...")
    overnight_hi, overnight_lo = compute_overnight_levels(full)

    rth = to_rth(full)
    rth["date_key"] = rth.index.date
    rth["overnight_high"] = rth["date_key"].map(overnight_hi)
    rth["overnight_low"] = rth["date_key"].map(overnight_lo)
    rth["overnight_range_size"] = rth["overnight_high"] - rth["overnight_low"]

    rth = find_sweeps_and_reclaims(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The closest structural analog yet to MNQ_CAA1's own successful LOW-overnight-range filter --")
    print("here the overnight session IS the reference level itself, not merely a related window.")


if __name__ == "__main__":
    main()
