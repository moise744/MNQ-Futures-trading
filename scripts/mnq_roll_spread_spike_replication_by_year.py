"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.301+) --
immediate year-by-year replication check on the Roll-spread-spike
-direction screen, triggered by Part I Sec 10's own standing rule: the
pooled result hit the dev-insignificant/validation-significant SAME-SIGN
asymmetry that section explicitly flags as suspicious (dev leaned
reversion at all 3 horizons, none significant; validation leaned
reversion at all 3, SIGNIFICANT at 10m/15m). Per that section and the
v19.30 placebo-diagnostic calibration, this must be checked against a
finer split BEFORE being reported as encouraging, not after.

Reuses build_signal() verbatim from the parent screen. Tests the
15-minute horizon (the stronger of the two significant validation
cells) independently in each of the 6 calendar years 2020-2025.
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
from mnq_roll_spread_spike_direction_evidence_gathering import build_signal, EXTREME_DECILE, BLOCK_SIZE

HORIZON_MIN = 15
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def run_year(rth: pd.DataFrame, year: int):
    block = rth[rth.index.year == year]
    valid = block.dropna(subset=["spread_spike_z"])
    threshold = valid["spread_spike_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_spike_z"] >= threshold) & (valid["bar_dir"] != 0)]

    log_close = np.log(block["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    sub_fwd = fwd.reindex(events.index).dropna()
    e = events.loc[sub_fwd.index]
    signed = sub_fwd * e["bar_dir"]
    if len(signed) < 30:
        print(f"  {year}: too few events (n={len(signed)}), skipping")
        return
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
    print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    print(f"\n{'=' * 90}\nYear-by-year replication, {HORIZON_MIN}-minute horizon "
          f"(escalation per Part I Sec 10's own suspicious dev-insig/val-sig asymmetry)\n{'=' * 90}")
    for y in YEARS:
        run_year(rth, y)


if __name__ == "__main__":
    main()
