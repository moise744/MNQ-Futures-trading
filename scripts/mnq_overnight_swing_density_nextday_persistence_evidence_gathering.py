"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.376+)
-- Track B, a genuinely fresh magnitude question built directly on the
overnight K=3 swing-point-density classifier just validated this segment
(v22.372, PROMISING/EXPLORATORY for magnitude, decisive two-gate pass,
5/6-year replication): does an overnight session's own swing-point
density predict the FOLLOWING day's overnight session's own choppiness,
i.e. does "choppiness" itself persist night-to-night the way realized
range does (v22.166/v22.379)?

Distinct from v22.372 itself (which tests overnight density -> SAME-
night's-following RTH range) -- this tests overnight density -> the
NEXT overnight session's own density, a persistence-of-complexity
question never asked before, structurally the same shape as the already-
validated daily RTH range-persistence classifier (v22.379) but applied
to the overnight session and to a fractal-complexity measure instead of
a raw range.

Also distinct from the already-tested "does a compressed session predict
a wider one" magnitude accounts (v22.166/167, v22.185/186) -- swing
DENSITY (a fractal-turning-point count, normalized by window length) is
a genuinely different construction than RANGE (max-min) or VOLUME
(summed), even though all three feed the same general "coiled spring"/
volatility-clustering family this program has now built five independent
members of.

Question A (magnitude) ONLY, per Part I Sec 6 -- no directional claim.
HIGH-density night followed by HIGH-density night (persistence) vs.
followed by LOW-density night (mean-reversion of complexity) -- both
directions tested with equal seriousness.

Construction: reuses v22.372's own `build_daily()` swing-density
computation verbatim (K=3 fractal confirmation, RTH-only entries/exits
per Part I Sec 2's hard no-overnight-exposure requirement, overnight
session used only to define the signal per Part I Sec 19). Standard dev
2020-2022/validation 2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_overnight_swing_count_rth_evidence_gathering import build_daily

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_next_night_density(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.sort_index().copy()
    daily["next_swing_density"] = daily["swing_density"].shift(-1)
    return daily.dropna(subset=["next_swing_density"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label} -- swing density -> NEXT overnight session's own density")
    print("=" * 90)
    terciles = daily["swing_density"].quantile([1 / 3, 2 / 3])
    low = daily[daily["swing_density"] <= terciles.iloc[0]]
    high = daily[daily["swing_density"] > terciles.iloc[1]]
    print(f"  n LOW-density nights: {len(low):,}, n HIGH-density nights: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["next_swing_density"].tolist(), low["next_swing_density"].tolist(),
                                      block_size_a=5, block_size_b=5, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean next-night density: {low['next_swing_density'].mean():.6f}")
    print(f"  HIGH mean next-night density: {high['next_swing_density'].mean():.6f}")
    print(f"  diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Building daily panel with overnight K=3 swing-point densities...")
    daily = build_daily(full)
    daily = add_next_night_density(daily)
    print(f"Total usable trading days (with a following-night reading): {len(daily):,}")

    dev = daily[(daily.index >= pd.Timestamp(DEV_START).date()) & (daily.index <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index >= pd.Timestamp(VAL_START).date()) & (daily.index <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Does overnight swing-point density (fractal-complexity/choppiness) persist night-to-night,")
    print("the way realized range already does (v22.166/379)? Question A (magnitude) only.")


if __name__ == "__main__":
    main()
