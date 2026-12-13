"""A fresh conditioning of the MNQ Doji-cluster breakout candidate
(v22.273/282, MARGINAL -- 3-of-6-year continuation replication, weak
cost-net picture) using the newly-validated Roll-implied-spread
liquidity classifier (v22.290, PROMISING/EXPLORATORY for magnitude).
Not a rescue (Part I Sec 12) -- independently motivated: does the
already-real continuation effect concentrate in a specific liquidity
regime (a genuinely new, distinct conditioning variable from every prior
attempt on this candidate)?

Mechanism, both tested equally: LOW-liquidity/HIGH-Roll-spread regime
(the "genuine imbalance, thin liquidity" account -- a real directional
resolution should carry more in a thinner market) vs. HIGH-liquidity/
LOW-Roll-spread regime (the "efficient, well-supported move" account --
a resolution in a deep, liquid market is more likely genuine and
persistent, not noise).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_doji_cluster_breakout_evidence_gathering import find_breakout_events, BLOCK_SIZE
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_roll_implied_spread_volatility_evidence_gathering import build_panel

HORIZON_MIN = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    roll_panel = build_panel(rth)  # has 'roll_spread', index = timestamp

    for start, end, label in [
        (DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})"),
        (VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})"),
    ]:
        print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
        block_rth = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())].copy()
        marked = find_breakout_events(block_rth)
        events = marked[marked["break_dir"] != 0].copy()

        block_roll = roll_panel[(roll_panel.index.date >= pd.Timestamp(start).date()) & (roll_panel.index.date <= pd.Timestamp(end).date())]
        events = events.join(block_roll[["roll_spread"]], how="inner")
        lo = block_roll["roll_spread"].quantile(1 / 3)
        hi = block_roll["roll_spread"].quantile(2 / 3)

        log_close = np.log(marked["close"])
        fwd = log_close.shift(-HORIZON_MIN) - log_close

        for name, sub in [("LOW-liquidity (HIGH Roll-spread)", events[events["roll_spread"] >= hi]),
                           ("HIGH-liquidity (LOW Roll-spread)", events[events["roll_spread"] <= lo])]:
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            signed = sub_fwd * e["break_dir"]
            print(f"\n  -- {name}: n={len(signed):,} --")
            if len(signed) < 30:
                print("    too few events, skipping")
                continue
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether Roll-implied-spread liquidity regime discriminates the Doji-cluster continuation effect.")


if __name__ == "__main__":
    main()
