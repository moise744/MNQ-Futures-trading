"""Year-by-year replication check on the MNQ midday-lull breakout screen
(mnq_midday_lull_breakout_evidence_gathering.py) -- required per RESEARCH_RULES.md
Part I Sec 10's own standing rule: the pooled result hit the exact
dev-insignificant/validation-significant asymmetry flagged as suspicious
(dev 5m p=0.2367, validation 5m p=0.0000), checked against a genuine
per-year split BEFORE being reported as encouraging.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_midday_lull_breakout_evidence_gathering import find_breakouts, BLOCK_SIZE

HORIZON = 5


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    marked = find_breakouts(rth)
    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    print(f"\n{'=' * 78}\nYear-by-year replication, 5-minute horizon\n{'=' * 78}")
    for year in range(2020, 2026):
        yr_mask = (marked.index.year == year) & (marked["break_dir"] != 0)
        events = marked.loc[yr_mask]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["break_dir"]).tolist()
        if len(signed) < 30:
            print(f"  {year}: n={len(signed)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "continuation" if res.point_estimate > 0 else "reversal"
        print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
